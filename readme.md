# Desafio B2BFlow - Automação de Mensagens (Supabase + Z-API)

Este projeto é uma automação em Python desenvolvida para o desafio técnico da B2BFlow. O sistema se conecta a um banco de dados Supabase, busca as pessoas cadastradas e envia uma mensagem personalizada via WhatsApp utilizando a API da Z-API.

## 🚀 Mensagem Enviada
O fluxo garante o disparo da mensagem exata solicitada:
`Olá, <nome_contato> tudo bem com você?`

---

## 📋 1. Setup da Tabela no Supabase

Para o funcionamento correto do script, é necessária uma tabela chamada `contatos` com a seguinte estrutura de colunas:

| Nome da Coluna | Tipo de Dado | Descrição |
| :--- | :--- | :--- |
| `id` | int8 (Primary Key) | Identificador único (Gerado automaticamente) |
| `nome` | text | Nome do contato (usado na personalização) |
| `telefone` | text | Número do WhatsApp com DDD (ex: 5511999999999) |

---

## 🔑 2. Variáveis de Ambiente (.env)

Crie um arquivo chamado `.env` na raiz do projeto (este arquivo está protegido pelo `.gitignore` e não deve ser enviado ao repositório público) e adicione as seguintes credenciais:

```env
SUPABASE_URL=sua_url_do_supabase_aqui
SUPABASE_KEY=sua_chave_anon_public_do_supabase_aqui
ZAPI_INSTANCE_ID=seu_id_de_instancia_zapi_aqui
ZAPI_CLIENT_TOKEN=seu_token_da_zapi_aqui