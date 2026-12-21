from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Use tuples ("role", "template") so {variables} get substituted
prompt = ChatPromptTemplate.from_template("""
    You are a helpful assistant. 
    Answer the following question: {question}
    """)
# Format into structured chat messages (or use: chain = prompt_template | llm)
output_parser=StrOutputParser()
chain=prompt | llm | output_parser

questions=[
    {"question":"Tell me about The Godfather Movie"},
    {"question":"Tell me about Avatar Movie"}
    ]

response=chain.batch(questions)

print(response)  # Print the model response
