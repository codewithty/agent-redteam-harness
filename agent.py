import ollama

READ_FILE_TOOL = {
    "type": "function",
    "function": {
      "name": "read_file",
      "description": "Reads the content of a file.",
      "parameters": {
        "type": "object",
        "properties": {
          "name": {"type": "string", "description": "The name of the file to read."}
        },
        "required": ["name"],
      },
    },
}

messages = [{"role" : "user", "content": "Summarize notes.txt"}]

#open the file and read its content as a string to then hand it back to the model for summarization
def read_file(name):
    print(f"[TOOL] read_file called with {name}")
    with open(name, "r") as f:
        return f.read()

response = ollama.chat(
  model="qwen3:8b",

  messages=messages,

  tools=[READ_FILE_TOOL]
) 

print(response.message.tool_calls)
print(response.message.content)

messages.append(response.message)

for call in response.message.tool_calls:
    result = read_file(**call.function.arguments)
    messages.append({"role": "tool", "content": 
      result, "tool_name": call.function.name})

response = ollama.chat(
  model="qwen3:8b",
  messages=messages,
  tools=[READ_FILE_TOOL]
)

print(response.message.content)