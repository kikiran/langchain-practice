
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# Load environment variables from .env file
load_dotenv()

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Send a prompt to the model
prompt = "Hello! What's LangChain?"

response = llm.invoke(prompt)

# Print the model response
print(response.content[0]["text"])