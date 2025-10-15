import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.types import GenerateContentResponse
from functions.get_files_info import schema_get_files_info

from prompts import system_prompt

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
    ]
)

def main():

    #Loading AI stuff
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client : genai.Client= genai.Client(api_key=api_key)
    contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    #Getting the prompt from script arguments
    verbose = "--verbose" in sys.argv
    args = []

    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args :
        print("AI Code Assistant")
        print("\nUsage: main.py <promt message> [--verbose]")
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)
    contents = sys.argv[1]

    #Creating list for prompting (later is processing it in loops)
    messages = [
        types.Content(role="user", parts=[types.Part(text= contents)])
    ]
    response = generate_content(client, messages, verbose, system_prompt)

    
#Generating the talk with the AI -- and the talk
def generate_content(client : genai.Client, messages, verbose, system_prompt) -> None:
    model_name = "gemini-2.0-flash-001"
    response : GenerateContentResponse = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )
    )

    #Printing out the response
    if verbose:
        print(f"User prompt: {messages[-1].parts[0].text}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.function_calls:
        print(f"Calling function: {response.function_calls[0].name}({response.function_calls[0].args})")
        return
    print(response.text)

    
if __name__ == "__main__":
    main()
