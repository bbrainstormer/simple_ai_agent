import os

from dotenv import load_dotenv
from google import genai

API_KEY_ENV_VAR = "GEMINI_API_KEY"
MODEL_NAME = "gemini-2.5-flash"


def main():
    load_dotenv()
    api_key = os.environ.get(API_KEY_ENV_VAR)
    if api_key is None:
        raise RuntimeError("API key not found")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
    )
    usage_metadata = response.usage_metadata
    if usage_metadata is None:
        raise RuntimeError(
            "Gemini did not return a usage metadata object; probably a failed API request"
        )
    print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
    print(f"Response tokens: {usage_metadata.candidates_token_count}")
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
