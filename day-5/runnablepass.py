from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Use tuples ("role", "template") so {variables} get substituted
prompt_template = ChatPromptTemplate.from_template("""
    You are a helpful assistant on {topic}. 
    Answer the following question: {question}
    """)


# Format into structured chat messages (or use: chain = prompt_template | llm)
output_parser=StrOutputParser()
chain=prompt_template | llm | output_parser 
chain.invoke({"topic":"movies","question":"Tell me about The Godfather movie"})

new_chain = RunnablePassthrough() | RunnablePassthrough.assign(topic=lambda x: "movies") | chain

response = new_chain.invoke({"question":"Tell me about Inception"})

print(response)
