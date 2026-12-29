from langchain_community.document_loaders import JSONLoader

loader = JSONLoader(file_path="./sample.json", jq_schema=".[]")
documents = loader.load()
print(documents[0].page_content)
print(documents[0].metadata)