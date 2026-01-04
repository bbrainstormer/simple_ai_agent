import sys
from typing import List

from google import genai
from google.genai import types

from config import MAX_ITERS, MODEL_NAME, SYSTEM_PROMPT
from functions import available_functions
from functions.call_function import call_function


def query_model(prompt: str, api_key: str, verbose=False):
    # Previous messages (and our prompt)
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    for _ in range(MAX_ITERS):
        # Previous messages (and our prompt)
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
        # Add our response to the context
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content is None:
                    continue
                messages.append(candidate.content)

        if verbose:
            print(f"System prompt: {SYSTEM_PROMPT}")
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
            print(f"Response tokens: {usage_metadata.candidates_token_count}")
            print("Response:")
        if response.function_calls:
            results: List[types.Part] = []
            for call in response.function_calls:
                if verbose:
                    print(f"Calling function: {call.name}({call.args})")
                result = call_function(call)
                if not result.parts:
                    raise RuntimeError("Function result has no parts")
                if not result.parts[0].function_response:
                    raise RuntimeError("Function response object does not exist")
                if not result.parts[0].function_response.response:
                    raise RuntimeError("Function response object has no response")
                results.append(result.parts[0])
                if verbose:
                    print(f"-> {result.parts[0].function_response.response}")
            # Add the results of any function calls to the context
            messages.append(types.Content(role="user", parts=results))
        else:
            print(response.text)
            return
    print(f"Error: response not returned after {MAX_ITERS} iterations")
    sys.exit(1)
