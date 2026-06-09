import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_PROMPT
from call_function import available_functions, call_function

def generate_content(client: genai.Client, messages: list[types.Content], verbosity: bool) -> bool:

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages, config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, tools=[available_functions])
    )

    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if (verbosity):
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    function_results: list[types.Part] = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_return = call_function(function_call=function_call, verbose=verbosity)
            if function_return.parts is None:
                raise ValueError("Parts is empty!")
            if function_return.parts[0].function_response is None:
                raise ValueError("Response is empty!")
            function_call_result: types.Part = function_return.parts[0]
            function_results.append(function_call_result)
            if verbosity:
                print(f"-> {function_call_result.function_response.response}")
        messages.append(types.Content(role="user", parts = function_results))
        return False

    elif response.text:
        print("Response:")
        print(response.text)

    return True

def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    _ = parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    _ = parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    _ = load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    return_loop: bool = True

    if args.verbose:
        print("User prompt:", args.user_prompt)

    for _ in range(20):
        return_loop = generate_content(client, messages, args.verbose)
        if return_loop:
            break

    if return_loop == False:
        print("The model didn't stop function calling!")
        exit(1)

if __name__ == "__main__":
    main()
