import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json

# use uv run main.py [user prompt]
def main():
  # Loads .env which has API key to access OpenRouter AIs.
  load_dotenv()
  api_key = os.environ.get("OPENROUTER_API_KEY")
  
  if api_key == None:
    raise RuntimeError("environment variable not found")

  # Client AI uses OpenRouter through OpenAI Python SDK.
  client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
  )

  # Sets arguments to run with this file in command prompt (ex. uv run main.py --verbose "Why is the sky blue?")
  parser = argparse.ArgumentParser("Chatbot")
  parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
  parser.add_argument("user_prompt", type=str, help="User prompt")
  args = parser.parse_args()

  # List of prompts to send to AI.
  messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
  ]

  generate_content(client, messages, args.verbose)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> None:
  # Loops AI agent, enabling it to have history of calling functions and receiving their values.
  # Loop ends when AI agent is finished or max iterations reached.
  # Limit of 20 iterations.
  for _ in range(20):
    # Response from AI created.
    response = client.chat.completions.create(
      model="openrouter/free", # AI model to use (any AI from the free ones available on OpenRouter)
      messages=messages, # messages for AI to respond to
      temperature=0, # temperature (value that determines how deterministic the response is...can make system prompt stronger)
      tools=available_functions,  # tools (available functions for AI)
    )
    if response.usage == None:
      raise RuntimeError("API request has likely failed")

    # Everything the AI has said thus far.
    message = response.choices[0].message
    # If there are no more tool calls, then AI agent is done and prints final response and returns to main.
    if not message.tool_calls:
      if verbose:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)
        print(f"Final response:\n{message.content}")   
        return
      else:
        print(f"Final response:\n{message.content}")   
        return
    messages.append(message)
    # The results of any tools it has used.
    for tool_call in message.tool_calls:
      if tool_call.type != "function":
        continue
      tool_call_result = call_function(tool_call, verbose)
      if not tool_call_result.get("content"):
        raise RuntimeError(f"Empty function response for {tool_call.function.name}")
      if verbose:
        print(f"-> {tool_call_result['content']}")
      messages.append(tool_call_result)
  
  # If loop reaches maximum amount of iterations, then an error has occurred and exits program.
  print("Error: Maximum amount of iterations reached by AI agent.")
  exit(1)

  #if verbose:
    #print("Prompt tokens:", response.usage.prompt_tokens)
    #print("Response tokens:", response.usage.completion_tokens)

  #message = response.choices[0].message
  #if not message.tool_calls:
    #print(f"Response:\n{message.content}")
    #return

  # If tool functions were used by LLM, lists them, then prints them. Otherwise, just ships response.
  #for tool_call in message.tool_calls:
    #if tool_call.type != "function":
      #continue
    #result_message = call_function(tool_call, verbose)
    #if not result_message.get("content"):
      #raise RuntimeError(f"Empty function response for {tool_call.function.name}")
    #if verbose:
      #print(f"-> {result_message['content']}")

  # If user sets --verbose flag, prints: 
  # the user's prompt
  # the token cost of sending the prompt
  # the token cost of AI's response
  # the AI's response
  # Otherwise, prints just the AI's response
  # message = response.choices[0].message
  #if args.verbose:
    # print(f"User prompt: {args.user_prompt}")
    # print(f"Prompt tokens: {response.usage.prompt_tokens}")
    # print(f"Response tokens: {response.usage.completion_tokens}")
    # print(f"Response:\n{message}")
  # else:
    # print(f"Response:\n{message}")

# If this file is executed as the main program, calls the main function.
if __name__ == "__main__":
  main()
