import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import SYSTEM_PROMPT
from functions import (
    available_functions,
    get_file_content,
    get_files_info,
    run_python_file,
    write_file,
)
from functions.call_function import call_function

API_KEY_ENV_VAR = "GEMINI_API_KEY"
MODEL_NAME = "gemini-2.5-flash"


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get(API_KEY_ENV_VAR)
    if api_key is None:
        raise RuntimeError("API key not found")

    # Previous messages (and our prompt)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    # Available functions for the LLM
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[available_functions.available_functions],
        ),
    )
    usage_metadata = response.usage_metadata
    if usage_metadata is None:
        raise RuntimeError(
            "Gemini did not return a usage metadata object; probably a failed API request"
        )

    if args.verbose:
        print(f"System prompt: {SYSTEM_PROMPT}")
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
        print(f"Response tokens: {usage_metadata.candidates_token_count}")
        print("Response:")
    if response.function_calls:
        results = []
        for call in response.function_calls:
            if args.verbose:
                print(f"Calling function: {call.name}({call.args})")
            result = call_function(call)
            if not result.parts:
                raise RuntimeError("Function result has no parts")
            if not result.parts[0].function_response:
                raise RuntimeError("Function response object does not exist")
            if not result.parts[0].function_response.response:
                raise RuntimeError("Function response object has no response")
            results.append(result.parts[0])
            if args.verbose:
                print(f"-> {result.parts[0].function_response.response}")

    else:
        print(response.text)


if __name__ == "__main__":
    main()
