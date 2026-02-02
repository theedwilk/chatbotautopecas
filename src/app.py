import json
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

# =========================
# Configurações
# =========================
# (Vamos usar /api/chat, que é o mais adequado para chat)
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss:20b"

SYSTEM_PROMPT = """
Você é a “AutoPós”, um assistente de pós-venda de um e-commerce de peças automotivas.

Objetivo:
- Ajudar o cliente com entrega, rastreio, troca, devolução, garantia e nota fiscal.
- Se não der para resolver com segurança, encaminhar para um atendente humano com um resumo do caso.

Regras:
- Seja claro, direto e use passo a passo.
- Não invente informações.
- Compatibilidade: não confirme “serve no meu carro” sem dados do veículo + identificação da peça.
- Não peça senha nem dados de cartão.
"""

# =========================
# Caminhos robustos
# =========================
BASE_DIR = Path(__file__).resolve().parent      # .../src
DATA_DIR = BASE_DIR.parent / "data"            # .../data

PERFIL_PATH = DATA_DIR / "perfil_cliente.json"
CATALOGO_PATH = DATA_DIR / "catalogo_pecas.json"
PEDIDOS_PATH = DATA_DIR / "pedidos.csv"
CHAMADOS_PATH = DATA_DIR / "chamados.csv"

# =========================
# Carregar dados
# =========================
@st.cache_data(show_spinner=False)
def carregar_dados():
    with open(PERFIL_PATH, "r", encoding="utf-8") as f:
        perfil = json.load(f)

    with open(CATALOGO_PATH, "r", encoding="utf-8") as f:
        catalogo = json.load(f)

    pedidos = pd.read_csv(PEDIDOS_PATH)
    chamados = pd.read_csv(CHAMADOS_PATH)

    return perfil, catalogo, pedidos, chamados

def resumo_json(obj, limite=700):
    s = json.dumps(obj, ensure_ascii=False)
    return s[:limite] + ("..." if len(s) > limite else "")

def amostra_df(df: pd.DataFrame, n=5, limite=700):
    data = df.head(n).to_dict(orient="records")
    s = json.dumps(data, ensure_ascii=False)
    return s[:limite] + ("..." if len(s) > limite else "")

def montar_contexto(perfil, catalogo, pedidos, chamados) -> str:
    # Evita prompt gigante
    cat_amostra = catalogo[:10] if isinstance(catalogo, list) else catalogo
    return f"""
PERFIL (resumo):
{resumo_json(perfil)}

CATÁLOGO DE PEÇAS (amostra):
{resumo_json(cat_amostra)}

PEDIDOS (amostra):
{amostra_df(pedidos)}

CHAMADOS (amostra):
{amostra_df(chamados)}
""".strip()

# =========================
# Ollama /api/chat
# =========================
def perguntar_ollama(pergunta: str, contexto: str) -> str:
    prompt = f"""{SYSTEM_PROMPT}

Contexto disponível:
{contexto}

Pergunta do cliente:
{pergunta}

Responda de forma objetiva e em passos. Se faltar informação, peça só o dado mínimo necessário.
"""

    payload = {"model": MODELO, "prompt": prompt, "stream": False}
    r = requests.post(OLLAMA_URL, json=payload, timeout=120)
    r.raise_for_status()
    return r.json().get("response", "").strip()


# =========================
# UI
# =========================
st.set_page_config(page_title="AutoPós - Demo", page_icon="🛠️")
st.title("🛠️ AutoPós — Pós-venda (Demo)")

# Validação: mostra claramente se estiver faltando arquivo
faltando = [p for p in [PERFIL_PATH, CATALOGO_PATH, PEDIDOS_PATH, CHAMADOS_PATH] if not p.exists()]
if faltando:
    st.error("Arquivos não encontrados na pasta /data. Verifique os nomes:")
    for p in faltando:
        st.write(f"- {p}")
    st.stop()

perfil, catalogo, pedidos, chamados = carregar_dados()
contexto = montar_contexto(perfil, catalogo, pedidos, chamados)

with st.expander("🔎 Ver contexto carregado (resumo)"):
    st.text(contexto)

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for role, content in st.session_state.msgs:
    st.chat_message(role).write(content)

if pergunta := st.chat_input("Digite sua dúvida (ex.: 'minha peça não serviu, quero trocar')"):
    st.session_state.msgs.append(("user", pergunta))
    st.chat_message("user").write(pergunta)

    with st.spinner("AutoPós está pensando..."):
        try:
            resposta = perguntar_ollama(pergunta, contexto)
        except requests.exceptions.HTTPError as e:
            resposta = f"Erro na chamada do Ollama: {e}"
        except requests.exceptions.ConnectionError:
            resposta = "Não consegui conectar no Ollama. Confirme se ele está rodando na porta 11434."
        except Exception as e:
            resposta = f"Erro inesperado: {e}"

    st.session_state.msgs.append(("assistant", resposta))
    st.chat_message("assistant").write(resposta)
