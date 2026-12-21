from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI


# Load environment variables from .env file
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Use tuples ("role", "template") so {variables} get substituted
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You're an assistant who's good at {ability}. Respond in 20 words or fewer",
        ),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ]
)

history = [
    {"role": "system", "content": "You're an assistant who's good at math. Respond in 20 words or fewer."},
    {"role": "user", "content": "What are the types of numbers?"},
    {"role": "assistant", "content": "There are several types of numbers, including natural numbers, whole numbers, integers, rational numbers, and irrational numbers."},
]

# Format into structured chat messages (or use: chain = prompt_template | llm)
base_chain = prompt | llm
response = base_chain.invoke(
    {"ability": "math", "input": "What are the other types?", "history":history}, 
)

print(response)
