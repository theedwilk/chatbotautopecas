# 🎯 Guia Prático - Configuração da Pamela no Copilot Studio

## 🚀 Início Rápido (10 minutos)

### ✅ Checklist Rápida
- [ ] Acesso ao Copilot Studio (copilotstudio.microsoft.com)
- [ ] Criar bot "Pamela PMZ"
- [ ] Configurar 3 tópicos principais
- [ ] Ativar Direct Line
- [ ] Copiar Secret Key
- [ ] Colar no código Python
- [ ] Testar!

---

## 📝 Passo 1: Criar o Bot

### 1.1 Acessar Copilot Studio
```
URL: https://copilotstudio.microsoft.com/
Login: Conta Microsoft da empresa
```

### 1.2 Criar Novo Copilot
```
1. Clicar em "Create" (canto superior esquerdo)
2. Selecionar "New copilot"
3. Preencher:
   Nome: Pamela PMZ
   Descrição: Assistente de pós-venda para peças automotivas
   Idioma: Portuguese (Brazil)
   Instruções: "Você é a Pamela, assistente virtual da PMZ Peças Automotivas. 
                Seja prestativa, profissional e empática ao ajudar clientes 
                com rastreamento de pedidos, garantias, trocas e suporte técnico."
```

---

## 🎯 Passo 2: Configurar Tópicos (Topics)

### Topic 1: Rastreamento de Pedidos

```yaml
Nome do Topic: "Rastreamento de Pedidos"

Trigger Phrases (Frases de ativação):
  - rastrear pedido
  - onde está meu pedido
  - tracking
  - status do pedido
  - código de rastreamento

Fluxo da Conversa:

1. [Message Node]
   Texto: "Claro! Vou te ajudar a rastrear seu pedido. 📦"

2. [Question Node]
   Pergunta: "Qual é o número do seu pedido? Está no formato #PMZ-XXXXX"
   Salvar resposta em: Topic.NumeroPedido
   Tipo de dado: Text

3. [Condition Node - OPCIONAL]
   Se NumeroPedido começa com "#PMZ-":
     ✅ Continue
   Caso contrário:
     ❌ Mostrar: "O número deve estar no formato #PMZ-XXXXX. Pode verificar?"

4. [Message Node]
   Texto: "Perfeito! Estou consultando o pedido {Topic.NumeroPedido}...
   
   Status: Em transporte
   Previsão de entrega: 2-3 dias úteis
   Última atualização: Saiu do centro de distribuição
   
   Posso ajudar com mais alguma coisa?"

5. [End of conversation]
```

**Para MVP/Demo:** Use mensagem estática
**Para Produção:** Adicione action node que chama Power Automate para buscar dados reais

---

### Topic 2: Garantia

```yaml
Nome do Topic: "Garantia e Defeitos"

Trigger Phrases:
  - garantia
  - peça com defeito
  - produto com problema
  - reclamação
  - peça quebrada

Fluxo:

1. [Message]
   "Que chato que aconteceu isso! Vou te ajudar com a garantia. 🛡️"

2. [Question]
   "Qual peça apresentou o problema?"
   Salvar em: Topic.PecaProblema

3. [Question]
   "Quando você comprou? (aproximadamente)"
   Salvar em: Topic.DataCompra

4. [Question]
   "Você tem o número do pedido?"
   Salvar em: Topic.NumeroPedido

5. [Message]
   "Entendi! Para a {Topic.PecaProblema}:
   
   ✅ Garantia: Ativa (se compra < 90 dias)
   📋 Próximos passos:
   1. Tire fotos da peça com defeito
   2. Envie por email: garantia@pmz.com.br
   3. Nossa equipe retorna em 24h
   
   Número do protocolo: #GAR-12345
   
   Mais alguma dúvida?"
```

---

### Topic 3: Suporte Técnico

```yaml
Nome do Topic: "Suporte Técnico"

Trigger Phrases:
  - suporte técnico
  - como instalar
  - instalação
  - compatibilidade
  - especificações
  - dúvida técnica

Fluxo:

1. [Message]
   "Claro! Posso ajudar com dúvidas técnicas. 🔧"

2. [Question - Choice]
   "Sobre qual peça você precisa de ajuda?"
   Opções:
   - Filtros (ar, óleo, combustível)
   - Pastilhas e discos de freio
   - Suspensão
   - Sistema elétrico
   - Outra peça
   
   Salvar em: Topic.TipoPeca

3. [Question]
   "Qual é o modelo do seu veículo?"
   Exemplo: "Gol G7 2020"
   Salvar em: Topic.ModeloVeiculo

4. [Message - Adaptável]
   Se Topic.TipoPeca == "Filtros":
     "Para o {Topic.ModeloVeiculo}, recomendamos:
     
     🔹 Filtro de Ar: PMZ-FA-1234
     🔹 Filtro de Óleo: PMZ-FO-5678
     🔹 Filtro de Combustível: PMZ-FC-9012
     
     Instalação: Pode fazer em casa com chave de filtro
     Tempo: 15-20 minutos
     
     Precisa de instruções específicas?"
   
   [Adapte para cada tipo de peça]

5. [End]
```

---

## 🔌 Passo 3: Ativar Direct Line

### 3.1 Acessar Configurações de Canais

```
1. No seu bot, clique em "Settings" (⚙️) no menu lateral
2. Vá em "Channels"
3. Procure por "Direct Line"
4. Clique em "Turn on" ou "Configure"
```

### 3.2 Obter Secret Key

```
1. Na tela do Direct Line, você verá:
   
   ┌─────────────────────────────────────┐
   │ Direct Line                         │
   ├─────────────────────────────────────┤
   │ Secret keys                         │
   │                                     │
   │ Key 1: ●●●●●●●●●●●●●  [Show]       │
   │ Key 2: ●●●●●●●●●●●●●  [Show]       │
   │                                     │
   │ [Regenerate]                        │
   └─────────────────────────────────────┘

2. Clique em "Show" na Key 1
3. Copie a chave (vai parecer com):
   "SeuBot.xY3kL9mN2pQ5rT8vW..."

4. GUARDE BEM! Vai usar no código Python
```

### 3.3 Endpoint URL

```
O endpoint é sempre:
https://directline.botframework.com/v3/directline

(Não precisa mudar, é padrão)
```

---

## 💻 Passo 4: Configurar no Código Python

### 4.1 Abrir app_copilot.py

```python
# Encontre estas linhas no início do arquivo:

COPILOT_ENDPOINT = "https://seu-copilot.azure.com/api/messages"
COPILOT_API_KEY = ""
COPILOT_BOT_ID = ""
```

### 4.2 Substituir pelos seus dados

```python
# COLE AQUI:

COPILOT_ENDPOINT = "https://directline.botframework.com/v3/directline"
COPILOT_API_KEY = "SeuBot.xY3kL9mN2pQ5rT8vW..."  # Cole a Secret Key aqui
COPILOT_BOT_ID = "pamela-pmz"
```

### 4.3 Salvar e testar

```bash
# No terminal:
python copilot_client.py

# Se ver isso, está funcionando! ✅
# ==================================================
# TESTE DE INTEGRAÇÃO - COPILOT STUDIO
# ==================================================
# 
# 🔄 Testando conexão com Copilot Studio...
# ✅ Conversa iniciada com sucesso!
#    Conversation ID: abc123...
# 🔄 Enviando mensagem de teste...
# ✅ Resposta recebida:
#    Olá! Eu sou a Pamela, assistente virtual da PMZ!
```

---

## 🎨 Passo 5: Melhorias Visuais (Opcional)

### Adicionar Avatar Customizado

No Copilot Studio:
```
Settings > Details > Bot icon
Upload: Logo PMZ ou foto da "Pamela"
```

### Personalizar Saudação

```
Settings > Generative AI > Content moderation

System message:
"Você é Pamela, assistente da PMZ Peças Automotivas.
Seja sempre:
- Prestativa e amigável
- Profissional
- Clara nas explicações
- Use emojis ocasionalmente (🚗 📦 🔧)
- Fale em português brasileiro"
```

---

## 🔧 Troubleshooting

### ❌ Erro: "401 Unauthorized"

**Problema:** Secret Key inválida ou expirada

**Solução:**
1. Volte no Copilot Studio
2. Channels > Direct Line
3. Clique em "Regenerate" na Key 1
4. Copie a nova chave
5. Atualize no código Python

---

### ❌ Erro: "Conversation not found"

**Problema:** Conversa expirou (30min de inatividade)

**Solução:**
- Reinicie o app Streamlit
- OU clique em "Nova Conversa" no sidebar

---

### ❌ Bot não responde nada

**Problema:** Topics não configurados ou bot não publicado

**Solução:**
1. Copilot Studio > Topics
2. Verifique se tem pelo menos 1 topic ativo
3. Clique em "Publish" (canto superior direito)
4. Aguarde publicação (1-2 min)
5. Teste novamente

---

### ❌ Resposta genérica: "Não entendi"

**Problema:** Trigger phrases não cobrem a pergunta

**Solução:**
1. Vá no topic relevante
2. Adicione mais "Trigger phrases"
3. Salve e publique
4. Teste com frases variadas

---

## 📊 Monitorar Performance

### Analytics no Copilot Studio

```
Menu > Analytics

Métricas importantes:
- Total de conversas
- Taxa de resolução
- Topics mais usados
- Satisfação do usuário
```

### Adicionar feedback no Streamlit

```python
# No final de cada conversa, adicione:

rating = st.feedback("thumbs")
if rating is not None:
    st.success("Obrigado pelo feedback!")
```

---

## 🏆 Checklist Final para Apresentação

Antes da demo na hackathon:

- [ ] Bot publicado e ativo
- [ ] Pelo menos 3 topics funcionando
- [ ] Direct Line configurado
- [ ] App Streamlit rodando bonito
- [ ] Testou todos os fluxos principais
- [ ] Preparou exemplo de cada funcionalidade
- [ ] Design sem "quadrado branco" estranho
- [ ] Resposta rápida (< 3 segundos)

---

## 💡 Dica Final

**Para impressionar os juízes:**

1. **Mostre a integração real** - "Olha, estou usando o Copilot Studio da Microsoft!"
2. **Destaque a escalabilidade** - "Posso adicionar novos tópicos em minutos"
3. **Mostre dados reais** - Se der tempo, conecte com Power Automate
4. **Interface bonita** - Design conta muito!
5. **Seja rápido** - Demo de 3-5min é ideal

---

Boa sorte! 🚀 Qualquer dúvida, estou aqui! 😊