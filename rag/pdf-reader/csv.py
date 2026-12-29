from langchain_community.document_loaders import CSVLoader


loader = CSVLoader(file_path="./employees.csv")

docs = loader.load()
print(docs[0].page_content[:100])
print(docs[0].metadata)