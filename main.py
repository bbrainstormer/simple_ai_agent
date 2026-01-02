import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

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

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=MODEL_NAME, contents=messages)
    usage_metadata = response.usage_metadata
    if usage_metadata is None:
        raise RuntimeError(
            "Gemini did not return a usage metadata object; probably a failed API request"
        )

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
        print(f"Response tokens: {usage_metadata.candidates_token_count}")
        print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
