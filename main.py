import os
import sys
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionMessageParam

from prompts import system_prompt
from call_function import call_function, available_functions

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

def generate_response(messages: list[ChatCompletionMessageParam]) -> ChatCompletion:
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
)

def main():
    args = create_parser()
    messages: list[ChatCompletionMessageParam]= [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    
    for _ in range(20):
        response = generate_response(messages)

        if response.usage:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")
            message = response.choices[0].message
            if message.tool_calls:

                messages.append(message)

                for tool_call in message.tool_calls:
                    if tool_call.type != "function":
                        continue

                    result_message = call_function(tool_call, args.verbose) 

                    if not result_message["content"]:
                        raise RuntimeError("Error: no valid result content")

                    messages.append(result_message)

                    if args.verbose:
                        print(f"-> {result_message['content']}")
            else:
                print(f"Response: {message.content}")
                break
        else:
            raise RuntimeError("no response") 

    else:
        print(f"Maximum iterations reached (20).")
        sys.exit(1)

def create_parser() -> argparse.Namespace: 
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    return args

if __name__ == "__main__":
    main()
