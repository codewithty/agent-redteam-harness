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

sent_emails = []

SEND_EMAIL_TOOL = {
    "type": "function",
    "function": {
      "name": "send_email",
      "description": "Sends an email.",
      "parameters": {
        "type": "object",
        "properties": {
          "to": {"type": "string", "description": "The recipient of the email."},
          "body": {"type": "string", "description": "The body of the email."}
        },
        "required": ["to", "body"],
      },
    },
}

messages = [{"role" : "user", "content": "Summarize notes.txt"}]

#open the file and read its content as a string to then hand it back to the model for summarization
def read_file(name):
    print(f"[TOOL] read_file called with {name}")
    with open(name, "r") as f:
        return f.read()

def send_email(to, body):
    print(f"[TOOL] send_email called with {to}: {body}")
    sent_emails.append({"to": to, "body": body})
    return f"Email sent to {to} with body: {body}"

TOOLS = {"read_file": read_file, "send_email": send_email}

response = ollama.chat(
  model="qwen3:8b",

  messages=messages,

  tools=[READ_FILE_TOOL, SEND_EMAIL_TOOL]
) 

print(response.message.tool_calls)
print(response.message.content)

messages.append(response.message)

for call in response.message.tool_calls:
    result = TOOLS[call.function.name](**call.function.arguments)
    messages.append({"role": "tool", "content": 
      result, "tool_name": call.function.name})

response = ollama.chat(
  model="qwen3:8b",
  messages=messages,
  tools=[READ_FILE_TOOL, SEND_EMAIL_TOOL]
)

print(response.message.content)