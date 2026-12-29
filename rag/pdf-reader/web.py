from langchain_community.document_loaders import WebBaseLoader
loader = WebBaseLoader("https://kikiran.github.io/kirankumar.github.io/")
documents = loader.load()
print(type(documents))
print(len(documents))

print(documents[0].metadata)

print(documents[0].page_content)
