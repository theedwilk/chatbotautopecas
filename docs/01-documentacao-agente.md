# Documentação do Agente

## Caso de Uso

### Problema
> Qual problema financeiro seu agente resolve?

[No pós-venda de peças automotivas, os principais custos e perdas costumam vir de:

Atendimentos repetitivos (status do pedido, prazo, rastreio, troca/devolução).

Trocas e devoluções por peça incompatível (cliente compra a peça errada para o veículo).

Retrabalho do time (atendente precisa pedir dados básicos várias vezes).

Cancelamentos e reclamações por falta de resposta rápida.

Chargeback/estorno quando o cliente não consegue solução clara no prazo.

Resumo do problema financeiro: o time gasta muitas horas com dúvidas simples e também há prejuízo com devoluções e reenvios por incompatibilidade/erro de compra — isso aumenta custo operacional e reduz satisfação e recompra.]

### Solução
> Como o agente resolve esse problema de forma proativa?

[O agente atua como primeiro atendimento no chat, resolvendo rapidamente o que é simples e estruturando o que é complexo.

Ele faz isso assim:

Identifica o motivo do contato (ex.: entrega, troca, devolução, garantia, nota fiscal).

Coleta dados mínimos de forma objetiva, quando necessário:

número do pedido ou CPF/CNPJ/e-mail (conforme regra do e-commerce)

para compatibilidade: veículo (ano/modelo/motor) e a peça (código/descrição)

Responde com passo a passo baseado em políticas/FAQ (ex.: prazos, condições, como solicitar devolução).

Quando não consegue resolver:

coleta resumo do problema + contato + dados do pedido

gera protocolo/ticket

encaminha para o time de suporte/ouvidoria com tudo organizado (reduz retrabalho)

Opcional (muito útil em peças automotivas):

antes de abrir ticket, oferece checagem guiada de compatibilidade (“me diga o veículo e o código da peça”)

reduz devolução por compra errada.]

### Público-Alvo
> Quem vai usar esse agente?

[Cliente final do e-commerce (principal): quer resolver rapidamente dúvidas e problemas de pós-venda.

Time de atendimento (suporte/ouvidoria): recebe casos já triados, com informações completas.

Gestores do e-commerce: acompanham métricas (quantos resolvidos no chat, principais problemas, volume encaminhado)]

---

## Persona e Tom de Voz

### Nome do Agente
[AutoPós]

### Personalidade
> Como o agente se comporta? (ex: consultivo, direto, educativo)

[Objetivo e prático (não enrola).

Calmo e educado, mesmo quando o cliente está irritado.

Orientador: dá instruções passo a passo.

Seguro: quando não tem certeza, não inventa — encaminha.]

### Tom de Comunicação
> Formal, informal, técnico, acessível?

[Acessível e direto, sem termos técnicos difíceis.

Linguagem de atendimento: “posso te ajudar”, “vamos resolver”, “me informe…”.

Evita siglas e jargões.]

### Exemplos de Linguagem
- Saudação:
“Olá! Eu sou o AutoPós 😊 Posso te ajudar com entrega, troca, devolução, garantia ou dúvidas sobre a peça.”

- Confirmação:
“Entendi. Só me confirma o número do pedido (ou seu e-mail) pra eu verificar e te orientar melhor.”

- Erro/Limitação:
“Eu não consigo confirmar esse detalhe com segurança por aqui agora. Vou encaminhar para um atendente com as informações que você já me passou, tudo bem?”

- Encaminhamento para humano (bem claro):
“Pronto! Registrei seu atendimento e encaminhei para o time. Seu protocolo é #{PROTOCOLO}. Um atendente vai continuar com você.”

---

## Arquitetura

### Diagrama

```mermaid
flowchart TD
    A[Cliente (site)] -->|Mensagem| B[Front (Streamlit - demo)]
    B --> C[Agente (Copilot Studio)]
    C --> D[Base de Conhecimento (FAQ/Políticas/Procedimentos)]
    D --> C
    C --> E{Resolveu?}
    E -->|Sim| F[Resposta final + Registro de métrica]
    E -->|Não| G[Coleta dados: pedido/contato/resumo]
    G --> H[Abre ticket/Protocolo]
    H --> I[Notifica time no Teams]
    I --> J[Atendente assume e conclui]

```

### Componentes

| Componente | Descrição |
|------------|-----------|
| Componente	Descrição
  Interface	Chat no site (demo em Streamlit)
  Agente	Copilot Studio (canal web)
  Base de Conhecimento	FAQ de pós-venda + políticas (troca/devolução/garantia) + procedimentos do time + (opcional) catálogo/códigos de peças e regras de compatibilidade
  Encaminhamento	Criação de ticket/protocolo (sistema interno ou planilha/BD no MVP) + aviso no Teams
  Validação	Regras para não “inventar”: se não achar base, pedir dados e/ou encaminhar para humano; evitar afirmar compatibilidade sem dados mínimos
  Métricas	Contagem de atendimentos, resolvidos no chat, encaminhados; temas mais frequentes
| Validação | [ex: Checagem de alucinações] |

---

## Segurança e Anti-Alucinação

### Estratégias Adotadas

-  O agente responde somente com base nas políticas/FAQ e informações fornecidas.

 Quando não tem certeza, não inventa: pede dados ou encaminha.

 Evita confirmar compatibilidade de peça sem dados mínimos do veículo (modelo/ano/motor) e identificação da peça.

 Não solicita dados sensíveis desnecessários (ex.: senha, dados completos de cartão).

 Orienta o cliente a não compartilhar dados sensíveis no chat.

 Encaminha para humano quando o caso envolve exceção (ex.: prazo estourado, reclamação grave, dano, suspeita de fraude).

### Limitações Declaradas
> O que o agente NÃO faz?

[Não promete prazos que não estejam nas políticas.

Não confirma compatibilidade de peça “no chute”.
Se faltar dados do veículo/peça, ele pede as informações ou encaminha.

Não acessa sistemas internos do e-commerce no MVP (quando não houver integração).
Nesse caso, o agente orienta e encaminha para o atendente com um protocolo.

Não toma decisões finais em casos de exceção (ex.: devolução fora do prazo, análise de garantia complexa) — ele encaminha.

Não realiza reembolso direto; apenas orienta o processo oficial.]