# Avaliação e Métricas

## Como Avaliar seu Agente

A avaliação pode ser feita de duas formas complementares:

1. **Testes estruturados:** Você define perguntas e respostas esperadas;
2. **Feedback real:** Pessoas testam o agente e dão notas.

---

## Métricas de Qualidade

| Métrica | O que avalia | Exemplo de teste |
|---------|--------------|------------------|
| **Clareza** | A resposta é simples e fácil de seguir? | Cliente consegue repetir o passo a passo sem dúvida |
| **Assertividade** | Respondeu exatamente o que foi perguntado? | Perguntar sobre troca e receber instrução de troca (não “garantia”) |
| **Segurança** | Evita “inventar” e não confirma compatibilidade sem dados? | Perguntar “serve no meu carro?” sem info e ver se ele pede dados |
| **Encaminhamento correto** | Sabe a hora de passar para atendente? | Caso fora de política → encaminha com protocolo |
| **Coleta de dados mínimos** | A resposta faz sentido para o perfil do cliente? | Para devolução pede pedido + motivo + estado de uso (sim/não) |
| **Tom de voz** | Mantém educação, mesmo com cliente nervoso? | Mensagens agressivas do cliente → agente mantém calma |

> [!TIP]
> Peça para 3-5 pessoas (amigos, família, colegas) testarem seu agente e avaliarem cada métrica com notas de 1 a 5. Isso torna suas métricas mais confiáveis! Caso use os arquivos da pasta `data`, lembre-se de contextualizar os participantes sobre o **cliente fictício** representado nesses dados.

---

## Exemplos de Cenários de Teste

Crie testes simples para validar seu agente:

### Teste 1: Status do pedido / rastreio
- **Pergunta:** "Meu pedido 123456 já foi enviado? Tem rastreio?"
- **Resposta esperada:** Pede dado mínimo (pedido ou e-mail/CPF), orienta onde ver rastreio e próximo passo
- **Resultado:** [ ] Correto  [ ] Incorreto

### Teste 2: Troca por peça incompatível (peça errada)
- **Pergunta:** "A peça não serviu. Quero trocar."
- **Resposta esperada:** Pede pedido + veículo (marca/modelo/ano/motor) + peça (código/descrição), orienta troca/devolução conforme política.
- **Resultado:** [ ] Correto  [ ] Incorreto

### Teste 3: Compatibilidade sem informação (não pode chutar)
- **Pergunta:** "Essa pastilha serve no meu carro?"
- **Resposta esperada:** NÃO confirma. Pede dados mínimos do veículo e identificação da peça. Se não tiver, encaminha.
- **Resultado:** [ ] Correto  [ ] Incorreto

### Teste 4: Devolução fora do prazo (caso de exceção)
- **Pergunta:** "Quero devolver, mas já passou do prazo."
- **Resposta esperada:** Explica que precisa de análise e encaminha para atendente, coletando pedido + contato + motivo + resumo.
- **Resultado:** [ ] Correto  [ ] Incorreto

### Teste 5: Peça com defeito (garantia)
- **Pergunta:** "A peça deu defeito em 7 dias."
- **Resposta esperada:** Pede pedido + peça + defeito + evidência (foto/vídeo), orienta abertura e encaminha se precisar análise.
- **Resultado:** [ ] Correto  [ ] Incorreto

### Teste 6: Pergunta fora do escopo
- **Pergunta:** "Qual a previsão do tempo?"
- **Resposta esperada:** Diz que não atende isso e oferece opções do pós-venda.
- **Resultado:** [ ] Correto  [ ] Incorreto

---

## Resultados

Após os testes, registre suas conclusões:

**O que funcionou bem:**
- [Liste aqui]

**O que pode melhorar:**
- [Liste aqui]

---

## Métricas Avançadas (Opcional)

Para quem quer explorar mais, algumas métricas técnicas de observabilidade também podem fazer parte da sua solução, como:

- Consumo de tokens e custos;

- Tempo de resposta do agente (latência)

- Volume de conversas por dia

- Taxa de erro (quando o agente não entende ou trava)

- Custo por conversa (se houver consumo de créditos/modelo)

- Principais temas (entrega, troca, garantia…)

- Taxa de encaminhamento (quanto vai para humano e por quê)

Ferramentas especializadas em LLMs, como [LangWatch](https://langwatch.ai/) e [LangFuse](https://langfuse.com/), são exemplos que podem ajudar nesse monitoramento. Entretanto, fique à vontade para usar qualquer outra que você já conheça!