from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader

pdf_dir = Path(__file__).resolve().parent / "pdfs"

loader = DirectoryLoader(path=str(pdf_dir), glob="**/*.pdf", loader_cls=PyMuPDFLoader, loader_kwargs={"mode": "page"}, use_multithreading=True,  max_concurrency=4)

## loading the loaders
def load_pdf():
    documents = loader.load()
    return documents

docs = load_pdf()

for i, chunk in enumerate(docs):
    print(f"Document {i+1}:")
    print(chunk.page_content)
    print("-" * 50)

