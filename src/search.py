import os
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema.runnable import RunnableLambda

from dotenv import load_dotenv
from store_factory import create_store

from prompt import PROMPT_TEMPLATE

load_dotenv()

store = create_store()

def search_context(pergunta: str) -> str:
    docs = store.similarity_search(pergunta, k=10)
    
    contexto = "\n".join([doc.page_content for doc in docs])
    return contexto

def search_prompt():
    try:
        llm = ChatOpenAI(model=os.getenv("OPENAI_CHAT_MODEL"), temperature=0)
        
        prompt_template = PromptTemplate(
            input_variables=["pergunta", "contexto"],
            template=PROMPT_TEMPLATE
        )
        
        def get_context(inputs):
            pergunta = inputs["pergunta"]
            contexto = search_context(pergunta)
            return {"pergunta": pergunta, "contexto": contexto}
        
        chain = (
            RunnableLambda(get_context) |
            prompt_template |
            llm |
            RunnableLambda(lambda x: x.content)
        )
        
        return chain
        
    except Exception as e:
        print(f"Erro ao criar chain: {e}")
        return None