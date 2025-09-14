
from search import search_prompt

def main():
    chain = search_prompt()
    
    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return
    
    while True:
        pergunta = input("PERGUNTA: ").strip()
        
        if pergunta.lower() in ["sair", "exit", "quit", ""]:
            print("Encerrando o chat. Obrigado!")
            break
        
        try:
            print("Assistente: Buscando informações...")

            resposta = chain.invoke({"pergunta": pergunta})
            
            print(f"RESPOSTA: {resposta}")
            print()
            
        except Exception as e:
            print(f"Erro: {e}")
            print("Tente novamente ou digite 'sair' para encerrar.")
            print()

if __name__ == "__main__":
    main()