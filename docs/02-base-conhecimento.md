# Base de Conhecimento

## Dados Utilizados

Descreva se usou os arquivos da pasta `data`, por exemplo:

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `faq_pos_venda.md` | MD | Responder dúvidas comuns (troca, devolução, prazos, rastreio, nota fiscal) |
| `politicas_troca_devolucao.md` | MD | Regras oficiais (prazo, condições, exceções, itens sem devolução etc.) |
| `politica_garantia.md` | MD | Orientar garantia (o que cobre, prazo, como acionar, documentos) |
| `motivos_contato.csv` | MD | Classificar o tipo de atendimento e gerar métricas (tema mais frequente) |

> [!TIP]
> **Quer um dataset mais robusto?** Você pode utilizar datasets públicos do [Hugging Face](https://huggingface.co/datasets) relacionados a finanças, desde que sejam adequados ao contexto do desafio.

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

[Sim. Para funcionar bem no contexto de peças automotivas e reduzir erro de orientação:

Organização por tema (intenção)
A FAQ e políticas foram estruturadas por tópicos claros:

entrega / rastreio

troca / devolução

garantia

nota fiscal

cancelamento / estorno

peça errada / incompatibilidade

peça com defeito / avaria

Regras de segurança (para não “chutar”)
Foi criado um bloco de regras simples para compatibilidade:

se o cliente pedir “serve no meu carro?”, o assistente só orienta se tiver dados mínimos (veículo + peça/código)

se faltar dado, o assistente pede a informação ou encaminha para atendente

Padronização de textos
Ajuste do tom para:

curto, educado, objetivo

sempre com “próximo passo” (o que o cliente faz agora)

Campos mínimos para encaminhar ao humano
Em vez de mandar o caso “solto”, padronizamos um “pacote”:

pedido / cpf/email / telefone (o mínimo permitido)

motivo do contato

resumo do problema

evidências (se houver: foto, vídeo, nota)]

---

## Estratégia de Integração

### Como os dados são carregados?
> Descreva como seu agente acessa a base de conhecimento.

[No MVP (hackathon), a ideia mais simples é:

Os arquivos MD/CSV/JSON ficam na pasta data/ do projeto.

O app em Streamlit pode:

carregar os arquivos no início (startup) e manter em memória, ou

carregar “sob demanda” quando o assunto aparece (ex.: quando o cliente escolhe “Troca/Devolução”).

Se o agente estiver no Copilot Studio, a base de conhecimento entra como:

conteúdo de referência (FAQ/políticas/procedimentos) dentro do próprio Copilot, e/ou

“mensagens/tópicos” com respostas padronizadas.]

### Como os dados são usados no prompt?
> Os dados vão no system prompt? São consultados dinamicamente?

[Para evitar respostas erradas, a regra do MVP é:

O agente responde com base em trechos da base (FAQ/políticas).

Se não encontrar regra clara, ele não inventa:

pede mais dados ou

encaminha para o atendente

Estratégias práticas (simples):

Respostas diretas por tópico (bom para hackathon):
“Entrega” sempre puxa o bloco de entrega, “Troca” puxa troca etc.

Busca por palavras-chave (se estiver no Streamlit com LLM local):
Procura no texto e retorna o trecho mais relevante para a resposta.

Compatibilidade como formulário guiado (se usar CSV opcional):
O agente pede veículo + código da peça e consulta a tabela.]

---

## Exemplo de Contexto Montado

> Mostre um exemplo de como os dados são formatados para o agente.

```
Contexto do Atendimento (Pós-venda - Peças Automotivas)

Cliente informou:
- Nome: (opcional)
- Pedido: 123456
- Tema: Troca / Devolução
- Problema: Recebi a peça, mas não serviu no meu veículo.

Dados do veículo (se aplicável):
- Veículo: Fiat Palio
- Ano: 2012
- Motor: 1.0
- Peça: Pastilha de freio (código ABC-123)

Regras da empresa (trechos relevantes):
- Troca/devolução: prazo X dias após recebimento.
- Condições: peça sem sinais de uso, com embalagem, etc.
- Quando encaminhar: se for exceção, divergência de entrega, ou cliente sem dados completos.

Ação esperada:
- Orientar passo a passo de devolução/troca.
- Se faltar dado essencial, solicitar dado.
- Se cliente pedir exceção fora do prazo, encaminhar para atendente.

```
