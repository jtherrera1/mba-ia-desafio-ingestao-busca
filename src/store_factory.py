import os
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

def create_store() -> PGVector:
    try:
        embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"))
        return PGVector(
            embeddings=embeddings,
            collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
            connection=os.getenv("DATABASE_URL"),
            use_jsonb=True,
        )
    except Exception as e:
        print(f"Erro ao criar PGVector: {e}")
        import traceback
        traceback.print_exc()
        return None
