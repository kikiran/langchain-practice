from langchain_community.document_loaders import JSONLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


## loading the loaders
loader = JSONLoader(
    file_path="./sample.json",
    jq_schema=".[]",
    text_content=False,
)
documents = loader.load()

## chunking
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=10)
chunks = text_splitter.split_documents(documents)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk.page_content)
    print("-" * 50)
    print(f"Total chunks created: {len(chunks)}")
