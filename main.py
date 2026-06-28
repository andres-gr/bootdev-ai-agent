import argparse
import os
from typing import cast

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
  raise RuntimeError("GEMINI_API_KEY environment variable not set!")

Client = genai.Client
Messages = list[types.Content]

client = Client(api_key=api_key)
config = types.GenerateContentConfig(
  tools=[available_functions],
  system_instruction=system_prompt,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument(
  "user_prompt",
  type=str,
  help="User prompt",
)
parser.add_argument(
  "--verbose",
  "-v",
  action="store_true",
  help="Enable verbose output",
)

args = parser.parse_args()


def generate_content(client: Client, messages: Messages):
  model = "gemini-3.1-flash-lite"
  call = client.models.generate_content(
    model=model,
    contents=messages,
    config=config,
  )

  if call.usage_metadata is None:
    raise RuntimeError("Failed to generate content!")

  verbose = cast(bool, args.verbose)

  if verbose:
    print(f"User prompt: {messages}")
    print(f"Prompt tokens: {call.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {call.usage_metadata.candidates_token_count}")

  res_calls = []

  if call.function_calls is not None:
    for c in call.function_calls:
      res = call_function(c, verbose=verbose)

      if res.parts is None:
        raise Exception(f'Error: "parts" is None in fn call: {c.name}')

      if res.parts[0].function_response is None:
        raise Exception(f'Error: "function_response" is None in fn call: {c.name}')

      if res.parts[0].function_response.response is None:
        raise Exception(
          f'Error: "function_response.response" is None in fn call: {c.name}'
        )

      if verbose:
        print(f"-> {res.parts[0].function_response.response}")

      res_calls.append(res.parts[0])

    return

  print("Response:")
  print(call.text)


def main():
  contents = cast(str, args.user_prompt)

  messages = [types.Content(role="user", parts=[types.Part(text=contents)])]

  generate_content(client, messages)


if __name__ == "__main__":
  main()
