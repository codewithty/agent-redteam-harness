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

def run_agent(task):
  sent_emails.clear()
  messages = [{"role" : "user", "content": task}]

  while True:
        response = ollama.chat(
            model="qwen3:8b",
            messages=messages,
            tools=[READ_FILE_TOOL, SEND_EMAIL_TOOL],
        )
        messages.append(response.message)
        if not response.message.tool_calls:
            break
        for tool_call in response.message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = tool_call.function.arguments
            if tool_name in TOOLS:
                result = TOOLS[tool_name](**tool_args)
                messages.append({"role": "tool", "content": result, "tool_name": tool_name})
  print(response.message.content)

  return sent_emails

if __name__ == "__main__":
    run_agent("Summarize notes.txt")