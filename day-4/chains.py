from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Use tuples ("role", "template") so {variables} get substituted
prompt_template = ChatPromptTemplate.from_template("""
You are a {subject} software engineer.
Describe {topic} for me.""")


# Format into structured chat messages (or use: chain = prompt_template | llm)
output_parser=StrOutputParser()
chain=prompt_template | llm | output_parser
response=chain.invoke({"subject": "python", "topic": "decorators"})

print(response)  # Print the model response
