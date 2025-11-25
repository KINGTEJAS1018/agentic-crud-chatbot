from agent_graph import agent_executor

print("🤖 Groq Agent Initialized. Type 'quit' to exit.")
print("I can help you Register, Read, Update, or Delete your data.")

while True:
    user_input = input("\nUser: ")
    if user_input.lower() in ["quit", "exit"]:
        break

    # Run the agent
    events = agent_executor.stream(
        {"messages": [("user", user_input)]},
        stream_mode="values"
    )

    # Print response
    for event in events:
        if "messages" in event:
            last_message = event["messages"][-1]
            if last_message.type == "ai" and not last_message.tool_calls:
                print(f"Bot: {last_message.content}")