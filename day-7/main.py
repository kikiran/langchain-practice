
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from config import GOOGLE_API_KEY
from railway_tools import railway_tools

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GOOGLE_API_KEY
)

# Create agent
agent = create_agent(
    model=llm,
    tools=railway_tools,
    system_prompt=(
        "You are a helpful assistant that can provide "
        "live train status information using the RailRadar API."
    ),
)

print("Agent is ready to provide live train status information.")
print("Enter 'exit' to quit the program.")

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        print("Exiting the program.")
        break

    try:
        response = agent.invoke({
            "messages": [
                {"role": "user", "content": user_input}
            ]
        })

        # Get the latest assistant response
        for message in reversed(response["messages"]):
            if message.type == "ai" and message.content:
                print(f"Agent: {message.content}")
                break

    except Exception as e:
        print(f"Error: {e}")
