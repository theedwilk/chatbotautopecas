import streamlit as st
import requests
import json
from datetime import datetime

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
# Cole aqui as credenciais do seu Copilot Studio
COPILOT_ENDPOINT = "https://seu-copilot.azure.com/api/messages"  # Substitua pela URL do seu bot
COPILOT_API_KEY = ""  # Sua chave de API (ou deixe vazio se não precisar)
COPILOT_BOT_ID = ""  # ID do seu bot no Copilot Studio

# CSS customizado - DESIGN MELHORADO SEM QUADRADO BRANCO
st.markdown("""
<style>
    /* Remove padding padrão do Streamlit */
    .main > div {
        padding-top: 2rem;
    }
    
    /* Estilo geral com gradiente */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Container do avatar */
    .avatar-container {
        text-align: center;
        padding: 2rem 0 1rem 0;
        margin-bottom: 1.5rem;
    }
    
    .avatar-circle {
        width: 130px;
        height: 130px;
        border-radius: 50%;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        margin: 0 auto 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 55px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.4);
        animation: pulse 3s ease-in-out infinite;
        border: 4px solid rgba(255,255,255,0.3);
    }
    
    @keyframes pulse {
        0%, 100% { 
            transform: scale(1); 
            box-shadow: 0 10px 40px rgba(0,0,0,0.4);
        }
        50% { 
            transform: scale(1.05); 
            box-shadow: 0 15px 50px rgba(0,0,0,0.5);
        }
    }
    
    .avatar-name {
        font-size: 2.5rem;
        font-weight: bold;
        color: white;
        margin-bottom: 0.3rem;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
    }
    
    .avatar-role {
        font-size: 1.1rem;
        color: rgba(255,255,255,0.95);
        font-style: italic;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.2);
    }
    
    /* Chat container - GLASSMORPHISM */
    .chat-container {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 2rem;
        max-width: 900px;
        margin: 0 auto 2rem auto;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        min-height: 450px;
        max-height: 600px;
        overflow-y: auto;
    }
    
    /* Scrollbar personalizada */
    .chat-container::-webkit-scrollbar {
        width: 8px;
    }
    
    .chat-container::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
    }
    
    .chat-container::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 10px;
    }
    
    .chat-container::-webkit-scrollbar-thumb:hover {
        background: rgba(255, 255, 255, 0.5);
    }
    
    /* Mensagens do usuário */
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 20px 20px 5px 20px;
        margin: 1rem 0 1rem auto;
        max-width: 75%;
        float: right;
        clear: both;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        word-wrap: break-word;
    }
    
    /* Mensagens da assistente */
    .assistant-message {
        background: rgba(255, 255, 255, 0.95);
        color: #333;
        padding: 1rem 1.5rem;
        border-radius: 20px 20px 20px 5px;
        margin: 1rem auto 1rem 0;
        max-width: 75%;
        float: left;
        clear: both;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        word-wrap: break-word;
    }
    
    .message-time {
        font-size: 0.7rem;
        color: rgba(255,255,255,0.8);
        margin-top: 0.5rem;
        font-style: italic;
    }
    
    .assistant-message .message-time {
        color: rgba(0,0,0,0.4);
    }
    
    /* Indicador de digitação */
    .typing-indicator {
        background: rgba(255, 255, 255, 0.9);
        color: #666;
        padding: 1rem 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        max-width: 150px;
        font-style: italic;
        animation: fadeIn 0.5s;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Input area */
    .stChatInput {
        position: sticky;
        bottom: 0;
        background: transparent;
    }
    
    .stChatInput > div > div {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        border: 2px solid rgba(255, 255, 255, 0.3);
        max-width: 900px;
        margin: 0 auto;
    }
    
    .stChatInput input {
        background: transparent !important;
        border: none !important;
        color: white !important;
        font-size: 16px !important;
    }
    
    .stChatInput input::placeholder {
        color: rgba(255, 255, 255, 0.7) !important;
    }
    
    /* Botões de ação rápida */
    .stButton > button {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(10px);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 0.6rem 1.2rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 500;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        background: rgba(255, 255, 255, 0.35);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.2);
    }
    
    /* Esconder elementos do Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Badge de status */
    .status-badge {
        background: rgba(76, 175, 80, 0.9);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.75rem;
        display: inline-block;
        margin-top: 0.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# ========================================
# FUNÇÃO DE INTEGRAÇÃO COM COPILOT STUDIO
# ========================================
def call_copilot_studio(user_message, conversation_id=None):
    """
    Envia mensagem para o Copilot Studio e retorna a resposta
    
    Args:
        user_message: Mensagem do usuário
        conversation_id: ID da conversa para manter contexto
    
    Returns:
        tuple: (resposta_texto, novo_conversation_id)
    """
    
    # Se não tiver configurado o endpoint, usa resposta de fallback
    if not COPILOT_ENDPOINT or COPILOT_ENDPOINT == "https://seu-copilot.azure.com/api/messages":
        return get_fallback_response(user_message), None
    
    try:
        # Preparar payload para o Copilot Studio
        # Formato pode variar dependendo da configuração do seu bot
        payload = {
            "message": user_message,
            "conversationId": conversation_id or st.session_state.get('conversation_id'),
            "locale": "pt-BR",
            "channelData": {
                "source": "pmz-streamlit"
            }
        }
        
        # Headers
        headers = {
            "Content-Type": "application/json"
        }
        
        # Adicionar autenticação se necessário
        if COPILOT_API_KEY:
            headers["Authorization"] = f"Bearer {COPILOT_API_KEY}"
        
        # Fazer requisição
        response = requests.post(
            COPILOT_ENDPOINT,
            headers=headers,
            json=payload,
            timeout=30
        )
        
        response.raise_for_status()
        
        # Processar resposta
        data = response.json()
        
        # Extrair texto da resposta (ajuste conforme seu bot retorna)
        bot_response = data.get('text') or data.get('message') or data.get('response')
        new_conversation_id = data.get('conversationId')
        
        return bot_response, new_conversation_id
        
    except requests.exceptions.RequestException as e:
        st.error(f"Erro ao conectar com Copilot Studio: {str(e)}")
        return get_fallback_response(user_message), None
    except Exception as e:
        st.error(f"Erro inesperado: {str(e)}")
        return "Desculpe, tive um problema temporário. Pode tentar novamente?", None

# ========================================
# RESPOSTA DE FALLBACK (quando não conectado ao Copilot)
# ========================================
def get_fallback_response(user_message):
    """Resposta padrão quando Copilot não está configurado"""
    message_lower = user_message.lower()
    
    if any(word in message_lower for word in ['rastrear', 'pedido', 'onde está', 'código']):
        return """Claro! Para rastrear seu pedido, preciso do número do pedido ou CPF cadastrado.

O número do pedido está no e-mail de confirmação, formato #PMZ-XXXXX.

Pode me informar o número do pedido? 📦"""
    
    elif any(word in message_lower for word in ['garantia', 'defeito', 'problema']):
        return """Entendo! A PMZ oferece garantia de fábrica em todas as peças originais.

Para te ajudar melhor:
• Qual peça apresentou problema?
• Quando foi a compra?
• Tem o número do pedido?

Com isso, verifico a cobertura da garantia! 🛡️"""
    
    elif any(word in message_lower for word in ['trocar', 'devolver', 'devolução', 'troca']):
        return """Sem problemas! Trocas e devoluções em até 7 dias, peça na embalagem original.

Para iniciar:
1. Número do pedido
2. Motivo da troca
3. Fotos (se houver defeito)

Qual o número do seu pedido? ↩️"""
    
    elif any(word in message_lower for word in ['técnico', 'instalação', 'como instalar', 'compatível']):
        return """Claro! Posso ajudar com dúvidas técnicas.

Qual peça você precisa de ajuda?
• Compatibilidade
• Instalação
• Especificações técnicas
• Dicas de manutenção 🔧"""
    
    elif any(word in message_lower for word in ['obrigad', 'valeu', 'ajudou']):
        return """Por nada! Fico feliz em ajudar! 😊

Se precisar de mais algo, estou por aqui.

Tenha um ótimo dia! 🚗✨"""
    
    else:
        return """Olá! Estou aqui para ajudar com:

• **Pedidos**: rastreamento e status
• **Produtos**: compatibilidade e estoque
• **Garantia**: trocas e devoluções
• **Suporte**: instalação e técnico

Como posso ajudar você? 🚗"""

# ========================================
# INICIALIZAR SESSÃO
# ========================================
if 'messages' not in st.session_state:
    st.session_state.messages = []
    st.session_state.conversation_id = None
    
    # Mensagem de boas-vindas
    welcome_msg = """Olá! Eu sou a **Pamela**, assistente virtual da PMZ! 🚗

Estou aqui para ajudar com:
• Rastreamento de pedidos
• Garantia e trocas
• Suporte técnico
• Dúvidas sobre produtos

Como posso ajudar você hoje?"""
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome_msg,
        "timestamp": datetime.now().strftime("%H:%M")
    })

if 'typing' not in st.session_state:
    st.session_state.typing = False

# ========================================
# INTERFACE
# ========================================

# Avatar e nome
copilot_status = "🟢 Conectado ao Copilot Studio" if COPILOT_ENDPOINT != "https://seu-copilot.azure.com/api/messages" else "🔴 Modo Demo"

st.markdown(f"""
<div class="avatar-container">
    <div class="avatar-circle">👩‍💼</div>
    <div class="avatar-name">Pamela</div>
    <div class="avatar-role">Assistente de Pós-Venda PMZ</div>
    <div class="status-badge">{copilot_status}</div>
</div>
""", unsafe_allow_html=True)

# Container do chat com mensagens
chat_container = st.container()
with chat_container:
    st.markdown('<div class="chat-container" id="chat-messages">', unsafe_allow_html=True)
    
    # Exibir mensagens
    for message in st.session_state.messages:
        role_class = "user-message" if message["role"] == "user" else "assistant-message"
        st.markdown(f"""
        <div class="{role_class}">
            {message["content"]}
            <div class="message-time">{message.get("timestamp", "")}</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Indicador de digitação
    if st.session_state.typing:
        st.markdown("""
        <div class="typing-indicator">
            Pamela está digitando...
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Ações rápidas
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

quick_actions = {
    "📦 Rastrear Pedido": "Gostaria de rastrear meu pedido",
    "🔧 Suporte Técnico": "Preciso de suporte técnico",
    "↩️ Trocas/Devoluções": "Quero fazer uma troca",
    "🛡️ Garantia": "Dúvidas sobre garantia"
}

for idx, (col, (label, action)) in enumerate(zip([col1, col2, col3, col4], quick_actions.items())):
    with col:
        if st.button(label, key=f"quick_{idx}", use_container_width=True):
            st.session_state.pending_message = action

# ========================================
# PROCESSAR INPUT
# ========================================

# Input do usuário
user_input = st.chat_input("Digite sua mensagem aqui...")

# Processar mensagem pendente ou input
if user_input or ('pending_message' in st.session_state):
    message = user_input or st.session_state.pop('pending_message', None)
    
    if message:
        # Adicionar mensagem do usuário
        st.session_state.messages.append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().strftime("%H:%M")
        })
        
        # Marcar como digitando
        st.session_state.typing = True
        st.rerun()

# Processar resposta quando estiver digitando
if st.session_state.typing and st.session_state.messages[-1]["role"] == "user":
    # Obter resposta do Copilot Studio
    user_msg = st.session_state.messages[-1]["content"]
    
    bot_response, new_conv_id = call_copilot_studio(
        user_msg, 
        st.session_state.conversation_id
    )
    
    # Atualizar conversation ID se retornou um novo
    if new_conv_id:
        st.session_state.conversation_id = new_conv_id
    
    # Adicionar resposta
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    st.session_state.typing = False
    st.rerun()

# ========================================
# SIDEBAR COM CONFIGURAÇÕES
# ========================================
with st.sidebar:
    st.title("⚙️ Configurações")
    
    st.markdown("---")
    st.subheader("📊 Estatísticas")
    st.metric("Total de Mensagens", len(st.session_state.messages))
    st.metric("Suas Mensagens", len([m for m in st.session_state.messages if m["role"] == "user"]))
    
    st.markdown("---")
    if st.button("🔄 Nova Conversa", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_id = None
        st.session_state.typing = False
        st.rerun()
    
    st.markdown("---")
    st.subheader("🔗 Configuração Copilot")
    st.info("""
    Para conectar ao Copilot Studio:
    
    1. Abra o arquivo `app_copilot.py`
    2. Configure as variáveis:
       - `COPILOT_ENDPOINT`
       - `COPILOT_API_KEY`
       - `COPILOT_BOT_ID`
    3. Reinicie a aplicação
    """)
    
    if COPILOT_ENDPOINT != "https://seu-copilot.azure.com/api/messages":
        st.success("✅ Copilot Configurado!")
    else:
        st.warning("⚠️ Usando modo demo")