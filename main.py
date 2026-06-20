import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Carrega as variáveis de ambiente
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

def buscar_contatos():
    # Se conecta ao Supabase e busca a lista de pessoas cadastradas.
    print("[LOG] Conectando ao Supabase para buscar os contatos...")
    try:
        # Inicializa o cliente
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        # Busca todas as pessoas cadastradas
        resposta = supabase.table("contatos").select("*").execute()
        return resposta.data
    except Exception as e:
        print(f"[ERRO] Falha ao conectar ou buscar dados no Supabase: {e}")
        return []

if __name__ == "__main__":
    print("[LOG] Iniciando etapa de integração com o banco de dados.")
    contatos = buscar_contatos()
    print(f"[LOG] Busca finalizada. Total de contatos encontrados: {len(contatos)}")