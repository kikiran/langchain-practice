from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda



# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


def get_len(text):
    print(text)
    return len(text)

def to_titlecase(text):
    return text.title()


# Use tuples ("role", "template") so {variables} get substituted
prompt = ChatPromptTemplate.from_template("Give me a one-line description of {topic}")


# Format into structured chat messages (or use: chain = prompt_template | llm)
output_parser=StrOutputParser()
chain=prompt | llm | output_parser |RunnableLambda(to_titlecase) | RunnableLambda(get_len)
result = chain.invoke({"topic": "AI"})
print("Length:", result)

