import argparse
import os
import config

from dotenv import load_dotenv
from google import genai
from google.genai import types

import call_functions as calls


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise Exception("API key (GEMINI_API_KEY) was not found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=config.system_prompt,
            tools=[calls.available_functions],
            temperature=0
        )
    )

    if resp.usage_metadata is None:
        raise RuntimeError("Failed API request!")
        
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
        

    if resp.function_calls:
        function_call_results_parts = list()
        
        for function_call in resp.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            
            function_call_result = calls.call_function(function_call)
            # Checking the result for problems
            if not function_call_result.parts:
                raise Exception(f"There are no parts after calling {function_call.name}")
            if not function_call_result.parts[0].function_response:
                raise Exception(f"function_response of {function_call.name} is empty")
            if not function_call_result.parts[0].function_response.response:
                raise Exception(f"function_response.response of {function_call.name} is empty")
            function_call_results_parts.append(function_call_result.parts[0])
            
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            
    else:
        print(resp.text)



if __name__ == "__main__":
    main()
