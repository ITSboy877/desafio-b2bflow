import os
from dotenv import load_dotenv

def inicializar_sistema():
    """
    Carrega as configurações iniciais do projeto.
    Este é o ponto de partida do desafio B2BFlow.
    """
    # Carrega as variáveis de ambiente do arquivo .env
    load_dotenv()
    
    print("[LOG] Ambiente carregado com sucesso.")
    
    # Validação simples para garantir que o ambiente local possui as chaves necessárias
    url_banco = os.getenv("SUPABASE_URL")
    if url_banco:
        print(f"[LOG] Configuração detectada para o projeto: {url_banco}")
    else:
        print("[AVISO] Nenhuma configuração de ambiente encontrada.")

if __name__ == "__main__":
    inicializar_sistema()