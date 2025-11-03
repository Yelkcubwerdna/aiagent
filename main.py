import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from functions.get_files_info import schema_get_files_info, available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def generate_content(system_prompt, messages, response, verbose=False):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt)
    )

    for candidate in response.candidates:
        messages.append(candidate.content)

    return handle_response(response, messages, verbose)

def handle_response(response, messages, verbose=False):
    done = True

    if response.function_calls == None:
        print(f'Final Response:\n{response.text}')
        result_message = response.text
    else:
        for function_call_part in response.function_calls:
            result = call_function(function_call_part, verbose)
            result_message = result.parts[0].function_response.response
            messages.append(types.Content(role='user', parts=[types.Part(function_response=types.FunctionResponse(name=function_call_part.name, response=result.parts[0].function_response.response))]))
            done = False
            
            try:
                if verbose:
                    print(f"-> {result_message}")
            except Exception as e:
                print(e)
                sys.exit()

    return (done, result_message, response)
    

def main():
    response=None
    verbose = False
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

tests.py doesn't need any arguments to run.
"""

    try:
        for i in range(1, len(sys.argv)):
            if i == 1:
                prompt = sys.argv[1]    
                messages = [
                    types.Content(role="user", parts=[types.Part(text=prompt)])
                ]
            elif sys.argv[i] == "--verbose":
                verbose = True

        if verbose:
            print(f"User prompt: {prompt}")
            print()
        
        result = generate_content(system_prompt, messages, response, verbose)
        count = 0
        
        while not result[0] and count < 20:
            try:
                result = generate_content(system_prompt, messages, response, verbose)
                count += 1
            except Exception as e:
                print(f'Loop Error: {e}')
                break
        
        if verbose:
            response = result[2]
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    except Exception as e:
        print("Must enter a prompt!")
        print(f'Exception: {e}')
        exit(1)


if __name__ == "__main__":
    main()
