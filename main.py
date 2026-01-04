import argparse
import os

from dotenv import load_dotenv

from config import API_KEY_ENV_VAR
from query_model import query_model


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get(API_KEY_ENV_VAR)
    if api_key is None:
        raise RuntimeError("API key not found")

    query_model(args.user_prompt, api_key, args.verbose)


if __name__ == "__main__":
    main()
