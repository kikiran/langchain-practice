from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Use tuples ("role", "template") so {variables} get substituted
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {subject} teacher."),
    ("human", "Tell me about {topic}."),
])

# Format into structured chat messages (or use: chain = prompt_template | llm)
messages = prompt_template.format_messages(subject="physics", topic="sound")
response = llm.invoke(messages)

print(response.content[0]["text"])  # Print the model response
