import os

from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from store_factory import create_store

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

def ingest_pdf():
    try:
        print("Iniciando ingestão do PDF...")

        pdf_path = Path(PDF_PATH)
        docs = PyPDFLoader(str(pdf_path)).load()

        splits = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150,
            add_start_index=False
        ).split_documents(docs)

        if not splits:
            raise SystemExit(0)

        enriched = [
            Document(
                page_content=d.page_content,
                metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
            )
            for d in splits
        ]

        ids = [f"doc-{i}" for i in range(len(enriched))]

        store = create_store()

        store.add_documents(documents=enriched, ids=ids)

        print(f"Ingestão concluída. {len(enriched)} documentos foram adicionados ao banco de dados.")

    except Exception as e:
        import traceback
        print(f"Ocorreu um erro durante a ingestão: {e}") 
        traceback.print_exc() 
        raise SystemExit(1)

if __name__ == "__main__":
    ingest_pdf()
