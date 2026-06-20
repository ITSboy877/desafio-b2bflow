import os
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Carrega as credenciais salvas no arquivo .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

def buscar_contatos():
    # Se conecta ao Supabase e busca a lista de pessoas cadastradas
    print("[LOG] Buscando pessoas cadastradas no Supabase...")
    try:
        # Inicializa o cliente do Supabase
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        # Busca o nome e telefone de todos os contatos
        resposta = supabase.table("contatos").select("nome, telefone").execute()
        return resposta.data
    except Exception as e:
        print(f"[ERRO] Erro ao conectar com o Supabase: {e}")
        return []

def enviar_mensagem_zapi(nome, telefone):
    # Envia a mensagem exata usando a API da Z-API
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_CLIENT_TOKEN}/send-text"
    
    # Texto EXATO exigido pelo desafio
    mensagem = f"Olá, {nome} tudo bem com você?"
    
    payload = {
        "phone": telefone,
        "message": mensagem
    }
    
    print(f"[LOG] Enviando mensagem para {nome}...")
    try:
        # Faz a requisição POST para a Z-API
        resposta = requests.post(url, json=payload, timeout=10)
        if resposta.status_code == 200:
            print(f"[SUCESSO] Mensagem enviada para {nome}!")
        else:
            print(f"[FALHA] Z-API respondeu com erro para {nome}. Código: {resposta.status_code}")
    except Exception as e:
        print(f"[ERRO] Erro de conexão ao enviar para {nome}: {e}")

def executar_fluxo():
    # Gerencia o fluxo completo de busca e envio
    print("[LOG] Iniciando o fluxo de automacao B2BFlow...")
    contatos = buscar_contatos()
    
    if not contatos:
        print("[AVISO] Nenhuma pessoa foi encontrada na tabela do Supabase.")
        return
        
    print(f"[LOG] Encontradas {len(contatos)} pessoas. Iniciando envios...\n")
    
    # Percorre a lista de contatos e faz o disparo
    for pessoa in contatos:
        nome = pessoa.get("nome")
        telefone = pessoa.get("telefone")
        
        if nome and telefone:
            enviar_mensagem_zapi(nome, telefone)

if __name__ == "__main__":
    executar_fluxo()