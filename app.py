import streamlit as st
import requests
import json
from datetime import datetime
import time

# Configuração da página
st.set_page_config(
    page_title="Pamela - Assistente PMZ",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========================================
# CONFIGURAÇÕES DO COPILOT STUDIO
# ========================================
COPILOT_ENDPOINT = "https://directline.botframework.com/v3/directline"
COPILOT_API_KEY = ""  # Cole sua Secret Key aqui
COPILOT_BOT_ID = "pamela-pmz"

# CSS customizado - CORES DA MARCA PMZ
st.markdown("""
<style>
    /* Remove elementos do Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Fundo com cores PMZ */
    .stApp {
        background: linear-gradient(135deg, #1a4d6d 0%, #0d2638 100%) !important;
        min-height: 100vh;
    }
    
    .main {
        background: transparent !important;
        padding: 1.5rem 1rem 120px 1rem !important;
    }
    
    /* Container do avatar */
    .avatar-section {
        text-align: center;
        padding: 1.5rem 0 1rem 0;
        margin-bottom: 1.5rem;
    }
    
    .avatar-circle {
        width: 110px;
        height: 110px;
        border-radius: 50%;
        background: linear-gradient(135deg, #2196F3 0%, #1a4d6d 100%);
        margin: 0 auto 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 45px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.5);
        animation: float 3s ease-in-out infinite;
        border: 3px solid rgba(255,255,255,0.4);
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
    }
    
    .avatar-name {
        font-size: 2.2rem;
        font-weight: bold;
        color: white;
        margin: 0;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
    }
    
    .avatar-role {
        font-size: 1rem;
        color: rgba(255,255,255,0.9);
        margin-top: 0.3rem;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.3);
    }
    
    .status-badge {
        display: inline-block;
        background: rgba(76, 175, 80, 0.95);
        color: white;
        padding: 0.35rem 0.9rem;
        border-radius: 20px;
        font-size: 0.75rem;
        margin-top: 0.8rem;
        box-shadow: 0 3px 12px rgba(0,0,0,0.3);
        font-weight: 600;
    }
    
    /* Área de mensagens */
    .messages-area {
        max-width: 850px;
        margin: 0 auto;
        padding: 0 1rem;
        min-height: 350px;
    }
    
    /* Mensagens do usuário - Azul PMZ */
    .user-message {
        background: linear-gradient(135deg, #1a4d6d 0%, #0d2638 100%);
        color: white;
        padding: 1rem 1.3rem;
        border-radius: 20px 20px 5px 20px;
        margin: 1.2rem 0 1.2rem auto;
        max-width: 70%;
        float: right;
        clear: both;
        box-shadow: 0 6px 18px rgba(0,0,0,0.4);
        word-wrap: break-word;
        border: 2px solid rgba(255,255,255,0.15);
    }
    
    /* Mensagens da Pamela - Branco */
    .assistant-message {
        background: rgba(255, 255, 255, 0.98);
        color: #1a4d6d;
        padding: 1rem 1.3rem;
        border-radius: 20px 20px 20px 5px;
        margin: 1.2rem auto 1.2rem 0;
        max-width: 70%;
        float: left;
        clear: both;
        box-shadow: 0 6px 18px rgba(0,0,0,0.3);
        word-wrap: break-word;
        border: 2px solid rgba(26, 77, 109, 0.2);
    }
    
    .message-content {
        font-size: 0.95rem;
        line-height: 1.5;
        margin-bottom: 0.4rem;
    }
    
    .message-time {
        font-size: 0.7rem;
        opacity: 0.7;
        font-style: italic;
        margin-top: 0.4rem;
    }
    
    .user-message .message-time {
        color: rgba(255,255,255,0.8);
    }
    
    .assistant-message .message-time {
        color: rgba(26, 77, 109, 0.6);
    }
    
    /* Indicador de digitação */
    .typing-indicator {
        background: rgba(255, 255, 255, 0.95);
        color: #1a4d6d;
        padding: 0.9rem 1.3rem;
        border-radius: 20px;
        margin: 1.2rem 0;
        max-width: 170px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        animation: pulse 1.5s ease-in-out infinite;
        font-size: 0.9rem;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    /* Clearfix */
    .messages-area::after {
        content: "";
        display: table;
        clear: both;
    }
    
    /* Área de ações rápidas - ESPAÇAMENTO CORRIGIDO */
    .quick-actions {
        max-width: 850px;
        margin: 1.5rem auto 1rem auto;
        padding: 0 1rem;
    }
    
    /* Botões - Cores PMZ */
    .stButton > button {
        background: rgba(26, 77, 109, 0.7) !important;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        color: white !important;
        border: 2px solid rgba(255, 255, 255, 0.3) !important;
        padding: 0.7rem 1.2rem !important;
        border-radius: 22px !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 5px 18px rgba(0,0,0,0.3) !important;
        width: 100% !important;
    }
    
    .stButton > button:hover {
        background: rgba(26, 77, 109, 0.9) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 7px 22px rgba(0,0,0,0.4) !important;
        border-color: rgba(255, 255, 255, 0.5) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0px) !important;
    }
    
    /* Input de chat - ESPAÇAMENTO CORRIGIDO */
    .stChatInput {
        position: fixed !important;
        bottom: 0 !important;
        left: 0 !important;
        right: 0 !important;
        background: rgba(26, 77, 109, 0.98) !important;
        backdrop-filter: blur(20px);
        padding: 1rem !important;
        z-index: 999;
        box-shadow: 0 -4px 20px rgba(0,0,0,0.4);
    }
    
    .stChatInput > div {
        max-width: 850px !important;
        margin: 0 auto !important;
    }
    
    .stChatInput input {
        background: rgba(255, 255, 255, 0.95) !important;
        border: 2px solid rgba(255, 255, 255, 0.4) !important;
        border-radius: 25px !important;
        color: #1a4d6d !important;
        font-size: 0.95rem !important;
        padding: 0.9rem 1.3rem !important;
    }
    
    .stChatInput input::placeholder {
        color: rgba(26, 77, 109, 0.6) !important;
    }
    
    .stChatInput input:focus {
        border-color: #1a4d6d !important;
        box-shadow: 0 0 15px rgba(26, 77, 109, 0.3) !important;
        background: white !important;
    }
    
    /* Espaçamento inferior correto */
    .main {
        padding-bottom: 90px !important;
    }
    
    /* Sidebar - Cores PMZ */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a4d6d 0%, #0d2638 100%) !important;
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Métricas na sidebar */
    [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 1.8rem !important;
    }
    
    /* Botão na sidebar */
    [data-testid="stSidebar"] .stButton > button {
        background: rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border: 2px solid rgba(255, 255, 255, 0.4) !important;
    }
    
    [data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(255, 255, 255, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# ========================================
# FUNÇÕES DO COPILOT
# ========================================

def call_copilot_studio(user_message, conversation_id=None):
    """Integração com Copilot Studio via Direct Line API"""
    
    if not COPILOT_API_KEY:
        return get_fallback_response(user_message), None
    
    try:
        headers = {
            "Authorization": f"Bearer {COPILOT_API_KEY}",
            "Content-Type": "application/json"
        }
        
        if not conversation_id:
            response = requests.post(
                f"{COPILOT_ENDPOINT}/conversations",
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            conversation_id = data.get('conversationId')
        
        message_payload = {
            "type": "message",
            "from": {"id": "user"},
            "text": user_message
        }
        
        requests.post(
            f"{COPILOT_ENDPOINT}/conversations/{conversation_id}/activities",
            headers=headers,
            json=message_payload,
            timeout=10
        )
        
        time.sleep(1.5)
        
        response = requests.get(
            f"{COPILOT_ENDPOINT}/conversations/{conversation_id}/activities",
            headers=headers,
            timeout=10
        )
        
        data = response.json()
        
        bot_messages = [
            activity for activity in data.get('activities', [])
            if activity.get('from', {}).get('id') != 'user'
            and activity.get('type') == 'message'
        ]
        
        if bot_messages:
            return bot_messages[-1].get('text'), conversation_id
        
        return get_fallback_response(user_message), conversation_id
        
    except Exception as e:
        return get_fallback_response(user_message), None

def get_fallback_response(user_message):
    """Resposta quando Copilot não está disponível"""
    message_lower = user_message.lower()
    
    if any(word in message_lower for word in ['rastrear', 'pedido', 'onde está', 'código', 'tracking']):
        return """📦 **Rastreamento de Pedido**

Para rastrear seu pedido, preciso do número dele!

O número está no e-mail de confirmação, no formato **#PMZ-XXXXX**

Pode me informar qual é o número do seu pedido?"""
    
    elif any(word in message_lower for word in ['garantia', 'defeito', 'problema', 'quebr', 'reclamação']):
        return """🛡️ **Garantia de Produto**

Que chato que isso aconteceu! Vou te ajudar.

A PMZ oferece:
• **7 dias** para trocas (produto sem uso)
• **Garantia de fábrica** para defeitos

Para te ajudar melhor:
1. Qual peça apresentou problema?
2. Quando você comprou?
3. Tem o número do pedido?"""
    
    elif any(word in message_lower for word in ['trocar', 'devolver', 'devolução', 'troca']):
        return """↩️ **Trocas e Devoluções**

Sem problemas! A PMZ aceita trocas em até **7 dias** após recebimento.

**Requisitos:**
✓ Peça na embalagem original
✓ Sem sinais de uso
✓ Nota fiscal

**Como fazer:**
1. Me informe o número do pedido
2. Motivo da troca
3. Fotos da peça (se houver defeito)

Qual é o número do seu pedido?"""
    
    elif any(word in message_lower for word in ['técnico', 'instalação', 'como instalar', 'compatível', 'especificação']):
        return """🔧 **Suporte Técnico**

Posso ajudar com dúvidas técnicas sobre nossas peças!

**O que você precisa?**
• Compatibilidade com seu veículo
• Instruções de instalação
• Especificações técnicas
• Dicas de manutenção

Me conte: qual peça você precisa de ajuda e qual o modelo do seu veículo?"""
    
    elif any(word in message_lower for word in ['obrigad', 'valeu', 'ajudou', 'thanks']):
        return """😊 **Por nada!**

Fico muito feliz em ajudar!

Se precisar de qualquer coisa, estou sempre por aqui. A PMZ agradece sua preferência!

Tenha um ótimo dia! 🚗✨"""
    
    elif any(word in message_lower for word in ['oi', 'olá', 'ola', 'hey', 'bom dia', 'boa tarde', 'boa noite']):
        return """👋 **Olá! Bem-vindo(a)!**

Eu sou a **Pamela**, assistente virtual da PMZ Peças e Pneus!

**Posso te ajudar com:**
• 📦 Rastreamento de pedidos
• 🛡️ Garantia e trocas
• 🔧 Suporte técnico
• 💡 Dúvidas sobre produtos

Como posso ajudar você hoje?"""
    
    else:
        return """💬 **Como posso ajudar?**

Estou aqui para te ajudar com:

**📦 Pedidos**
Rastreamento, status e prazos de entrega

**🛡️ Garantia**
Informações sobre cobertura e como acionar

**↩️ Trocas/Devoluções**
Processo e requisitos

**🔧 Suporte Técnico**
Instalação, compatibilidade e especificações

Pode me contar o que você precisa?"""

# ========================================
# INICIALIZAR SESSÃO
# ========================================

if 'messages' not in st.session_state:
    st.session_state.messages = []
    st.session_state.conversation_id = None
    
    welcome = """👋 **Olá! Bem-vindo(a)!**

Eu sou a **Pamela**, assistente virtual da PMZ Peças e Pneus! 🚗

**Posso te ajudar com:**
• 📦 Rastreamento de pedidos
• 🛡️ Garantia e trocas
• 🔧 Suporte técnico
• 💡 Dúvidas sobre produtos

Como posso ajudar você hoje?"""
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome,
        "timestamp": datetime.now().strftime("%H:%M")
    })

if 'typing' not in st.session_state:
    st.session_state.typing = False

# ========================================
# INTERFACE
# ========================================

# Avatar
copilot_status = "🟢 Conectado" if COPILOT_API_KEY else "🟡 Modo Demo"

st.markdown(f"""
<div class="avatar-section">
    <div class="avatar-circle">👩‍💼</div>
    <h1 class="avatar-name">Pamela</h1>
    <p class="avatar-role">Assistente de Pós-Venda PMZ Peças e Pneus</p>
    <span class="status-badge">{copilot_status}</span>
</div>
""", unsafe_allow_html=True)

# Área de mensagens
st.markdown('<div class="messages-area">', unsafe_allow_html=True)

for message in st.session_state.messages:
    role_class = "user-message" if message["role"] == "user" else "assistant-message"
    st.markdown(f"""
    <div class="{role_class}">
        <div class="message-content">{message["content"]}</div>
        <div class="message-time">{message.get("timestamp", "")}</div>
    </div>
    """, unsafe_allow_html=True)

if st.session_state.typing:
    st.markdown("""
    <div class="typing-indicator">
        Pamela está digitando...
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Ações rápidas
st.markdown('<div class="quick-actions">', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

quick_actions = {
    "📦 Rastrear": "Gostaria de rastrear meu pedido",
    "🔧 Suporte": "Preciso de suporte técnico",
    "↩️ Trocas": "Quero fazer uma troca",
    "🛡️ Garantia": "Dúvidas sobre garantia"
}

for idx, (col, (label, action)) in enumerate(zip([col1, col2, col3, col4], quick_actions.items())):
    with col:
        if st.button(label, key=f"quick_{idx}"):
            st.session_state.pending_message = action

st.markdown('</div>', unsafe_allow_html=True)

# ========================================
# PROCESSAR INPUT
# ========================================

user_input = st.chat_input("Digite sua mensagem aqui...")

if user_input or ('pending_message' in st.session_state):
    message = user_input or st.session_state.pop('pending_message', None)
    
    if message:
        st.session_state.messages.append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().strftime("%H:%M")
        })
        
        st.session_state.typing = True
        st.rerun()

if st.session_state.typing and st.session_state.messages[-1]["role"] == "user":
    user_msg = st.session_state.messages[-1]["content"]
    
    bot_response, new_conv_id = call_copilot_studio(
        user_msg,
        st.session_state.conversation_id
    )
    
    if new_conv_id:
        st.session_state.conversation_id = new_conv_id
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    st.session_state.typing = False
    st.rerun()

# ========================================
# SIDEBAR
# ========================================

with st.sidebar:
    st.title("⚙️ Configurações")
    
    st.markdown("---")
    st.subheader("📊 Estatísticas")
    total_msgs = len(st.session_state.messages)
    user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
    
    st.metric("Total de Mensagens", total_msgs)
    st.metric("Suas Perguntas", user_msgs)
    
    st.markdown("---")
    if st.button("🔄 Nova Conversa", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_id = None
        st.session_state.typing = False
        st.rerun()
    
    st.markdown("---")
    st.subheader("ℹ️ Sobre")
    st.info("""
    **Pamela v1.0**
    
    Assistente virtual de pós-venda da PMZ Peças e Pneus.
    
    Desenvolvido para Hackathon 2024
    """)