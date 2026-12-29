
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("./example.pdf")
pages = loader.load_and_split() 
print(pages[0].metadata)
print(pages[0].page_content)
print("No. of pages", len(pages))