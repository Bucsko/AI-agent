import os
import sys
from dotenv import load_dotenv
from google import genai


def main():

    #Loading AI stuff
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    #Getting the prompt from script arguments
    if len(sys.argv) == 1 :
        print("Not enough arguments. main.py <promt message>")
        sys.exit(1)
    contents = sys.argv[1]
    #Testing GenAi accessable
    model = "gemini-2.0-flash-001"
    answer = client.models.generate_content(model= model, contents= contents)
    print(answer.text)
    print(f"Prompt tokens: {answer.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {answer.usage_metadata.candidates_token_count}")

    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
