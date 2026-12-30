from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

## loading the loaders
loader = PyPDFLoader("./example.pdf")
pages = loader.load_and_split() 

## chunking the pages
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=10)
chunks = text_splitter.split_documents(pages)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk.page_content)
    print("-" * 50)
    print(f"Total chunks created: {len(chunks)}")

