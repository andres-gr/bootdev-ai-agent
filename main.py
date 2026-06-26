import argparse
import os
from typing import cast

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')

if api_key is None:
  raise RuntimeError('GEMINI_API_KEY environment variable not set!')

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument(
  'user_prompt',
  type=str,
  help='User prompt',
)
args = parser.parse_args()


def main():
  contents = cast(str, args.user_prompt)
  model = 'gemini-3.1-flash-lite'

  call = client.models.generate_content(model=model, contents=contents)

  if call.usage_metadata is None:
    raise RuntimeError('Failed to generate content!')

  print(f'User prompt: {contents}')
  print(f'Prompt tokens: {call.usage_metadata.prompt_token_count}')
  print(f'Response tokens: {call.usage_metadata.candidates_token_count}')

  print('Response:')
  print(call.text)


if __name__ == '__main__':
  main()
