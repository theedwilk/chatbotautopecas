# 🤖 Guia de Integração - Pamela + Microsoft Copilot Studio

## 📋 Pré-requisitos

- Conta Microsoft com acesso ao Copilot Studio
- Bot já criado no Copilot Studio (Pamela)
- Python 3.8+ instalado
- Streamlit instalado

## 🔧 Passo a Passo - Configuração do Copilot Studio

### 1️⃣ Criar o Bot no Copilot Studio

1. Acesse [https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)
2. Clique em "Create" > "New copilot"
3. Configure:
   - **Nome**: Pamela PMZ
   - **Idioma**: Portuguese (Brazil)
   - **Descrição**: Assistente de pós-venda para peças automotivas

### 2️⃣ Configurar Topics (Tópicos de Conversa)

Crie os seguintes tópicos no Copilot Studio:

#### Topic: Rastreamento de Pedidos
```
Trigger phrases:
- rastrear pedido
- onde está meu pedido
- tracking
- código de rastreamento

Message node:
"Para rastrear seu pedido, preciso do número. Ele está no formato #PMZ-XXXXX."

Question node (Entity: text):
"Qual é o número do seu pedido?"

Action node:
- Chama API/Power Automate para buscar status
- Retorna informações do pedido
```

#### Topic: Garantia
```
Trigger phrases:
- garantia
- peça com defeito
- produto com problema
- reclamação

Message:
"Vou te ajudar com a garantia! A PMZ oferece 7 dias para trocas e garantia de fábrica."

Questions:
1. Qual peça apresentou problema?
2. Quando foi a compra?
3. Tem o número do pedido?
```

#### Topic: Suporte Técnico
```
Trigger phrases:
- instalação
- como instalar
- compatibilidade
- especificações técnicas

Message:
"Posso ajudar com dúvidas técnicas sobre nossas peças!"

Question:
"Qual peça você precisa de ajuda?"
```

### 3️⃣ Publicar o Bot como Canal (Channel)

1. No Copilot Studio, vá em **Settings** > **Channels**
2. Ative o canal **Custom Website** ou **Direct Line**
3. Copie as credenciais:
   - **Endpoint URL** (Direct Line endpoint)
   - **Secret Key** (API Key)
   - **Bot ID**

### 4️⃣ Obter Credenciais da API

#### Para Direct Line (Recomendado):

1. Vá em **Settings** > **Channels** > **Direct Line**
2. Clique em "Show" para revelar as chaves
3. Copie uma das chaves (Secret keys)

O endpoint será no formato:
```
https://directline.botframework.com/v3/directline/conversations
```

### 5️⃣ Configurar o Streamlit App

Abra o arquivo `app_copilot.py` e edite:

```python
# ========================================
# CONFIGURAÇÕES DO COPILOT STUDIO
# ========================================

# Para Direct Line API
COPILOT_ENDPOINT = "https://directline.botframework.com/v3/directline"
COPILOT_API_KEY = "SUA_SECRET_KEY_AQUI"  # Cole a secret key copiada
COPILOT_BOT_ID = "pamela-pmz"  # ID do seu bot
```

### 6️⃣ Atualizar a Função de Chamada

Para Direct Line, use este código (já está no `app_copilot.py` mas vou detalhar):

```python
def call_copilot_studio(user_message, conversation_id=None):
    """Chama o Copilot via Direct Line API"""
    
    headers = {
        "Authorization": f"Bearer {COPILOT_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Iniciar conversa se não existir
    if not conversation_id:
        response = requests.post(
            f"{COPILOT_ENDPOINT}/conversations",
            headers=headers
        )
        data = response.json()
        conversation_id = data['conversationId']
    
    # Enviar mensagem
    message_payload = {
        "type": "message",
        "from": {"id": "user"},
        "text": user_message
    }
    
    requests.post(
        f"{COPILOT_ENDPOINT}/conversations/{conversation_id}/activities",
        headers=headers,
        json=message_payload
    )
    
    # Obter resposta
    time.sleep(1)  # Aguardar processamento
    response = requests.get(
        f"{COPILOT_ENDPOINT}/conversations/{conversation_id}/activities",
        headers=headers
    )
    
    data = response.json()
    
    # Extrair última mensagem do bot
    bot_messages = [
        activity for activity in data.get('activities', [])
        if activity.get('from', {}).get('id') != 'user'
    ]
    
    if bot_messages:
        return bot_messages[-1].get('text'), conversation_id
    
    return "Desculpe, não consegui processar sua mensagem.", conversation_id
```

## 🔐 Variáveis de Ambiente (Recomendado)

Para maior segurança, use variáveis de ambiente:

### Windows:
```batch
setx COPILOT_API_KEY "sua_chave_aqui"
setx COPILOT_ENDPOINT "https://directline.botframework.com/v3/directline"
```

### Linux/Mac:
```bash
export COPILOT_API_KEY="sua_chave_aqui"
export COPILOT_ENDPOINT="https://directline.botframework.com/v3/directline"
```

No código Python:
```python
import os

COPILOT_API_KEY = os.getenv("COPILOT_API_KEY")
COPILOT_ENDPOINT = os.getenv("COPILOT_ENDPOINT")
```

## 🧪 Testar a Integração

1. Execute o app:
```bash
streamlit run app_copilot.py
```

2. Envie uma mensagem de teste:
   - "Olá"
   - "Rastrear pedido"
   - "Preciso de ajuda"

3. Verifique no Copilot Studio:
   - Analytics > Conversations
   - Veja se a conversa aparece lá

## 🚀 Funcionalidades Avançadas

### Conectar com Power Automate

No Copilot Studio, você pode criar flows para:

1. **Buscar dados reais de pedidos**:
   - Topic: Rastreamento
   - Action: Call Power Automate flow
   - Flow consulta banco de dados/API

2. **Criar tickets automaticamente**:
   - Topic: Problema/Reclamação
   - Action: Criar registro no Dynamics/SharePoint

3. **Enviar e-mails**:
   - Action: Send email via Power Automate
   - Notificar equipe sobre casos urgentes

### Adicionar Entidades Personalizadas

No Copilot Studio:
1. **Entities** > **New entity**
2. Exemplos:
   - `NumPedido`: regex `#PMZ-\d{5}`
   - `TipoPeca`: lista (filtro de ar, óleo, freio, etc.)
   - `Urgencia`: baixa, média, alta

### Configurar Handoff (Transferir para Humano)

```
Topic: Escalação
Trigger: "falar com atendente"

Action:
- Create ticket in Dynamics
- Notify support team
- Message: "Vou transferir você para nossa equipe..."
```

## 📊 Monitoramento

### No Copilot Studio:
- Analytics > Sessions
- Analytics > Topics
- Analytics > Sentiment

### No Streamlit:
Adicione métricas no sidebar:
```python
st.sidebar.metric("Taxa de Resolução", "87%")
st.sidebar.metric("Tempo Médio", "2.5 min")
st.sidebar.metric("Satisfação", "4.5⭐")
```

## 🐛 Troubleshooting

### Erro 401 Unauthorized
- Verifique se a API Key está correta
- Confirme se o bot está publicado
- Regenere a chave se necessário

### Erro 404 Not Found
- Confirme o endpoint URL
- Verifique se o bot existe e está ativo

### Bot não responde
- Aguarde 1-2 segundos após enviar mensagem
- Verifique se os tópicos estão configurados
- Teste direto no Copilot Studio primeiro

### Resposta genérica
- Configure mais tópicos no Copilot
- Adicione mais trigger phrases
- Use entidades para capturar informações

## 📚 Recursos Adicionais

- [Documentação Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/)
- [Direct Line API Reference](https://learn.microsoft.com/en-us/azure/bot-service/rest-api/bot-framework-rest-direct-line-3-0-api-reference)
- [Power Automate + Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow)

## ✅ Checklist para Apresentação

- [ ] Bot configurado no Copilot Studio
- [ ] Pelo menos 3 tópicos criados
- [ ] Direct Line configurado
- [ ] API Key obtida e configurada
- [ ] App Streamlit rodando
- [ ] Teste de integração OK
- [ ] Resposta personalizada da Pamela
- [ ] Design bonito sem quadrado branco
- [ ] Demo pronta para apresentar

Boa sorte na hackathon! 🏆