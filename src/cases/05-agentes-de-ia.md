---
slug: agentes-de-ia
titulo: Agentes de IA com papéis e permissões
resumo: >-
  Bases de conhecimento em Obsidian operadas por agentes de IA, cada um com seu papel e seu limite
  de escrita: na minha rotina de trabalho e no dia a dia de uma agência de social media.
frente: IA
contexto: Projeto autoral e Intuitiva BI
periodo: "2026"
capa_numero: "IA com limites"
capa_rotulo: "cada agente escreve só onde o papel permite"
ordem: 5
stack: [Agentes de IA, LLMs, Obsidian, Markdown, n8n, Docker, Telegram]
fluxo_titulo: Como os agentes trabalham
fluxo:
  - titulo: Entrada
    detalhe: Ideias, pedidos e documentos chegam por uma caixa de entrada ou pelo Telegram.
  - titulo: Base de conhecimento
    detalhe: Notas em Markdown com regras escritas para os agentes, uma pasta por projeto ou cliente.
  - titulo: Agentes com papéis
    detalhe: Cada agente lê o que precisa e só escreve onde o papel permite.
  - titulo: Revisão humana
    detalhe: Aprovar, publicar e falar com o cliente continuam com as pessoas.
---

## O problema

Numa agência de social media, a IA que escrevia a primeira versão da copy dos posts **misturava
informações e padrões de clientes diferentes**. Na minha própria rotina, projetos, clientes e ideias
ficavam espalhados em muitas pastas, sem um lugar em que um agente pudesse se orientar sem abrir tudo.

## O que eu fiz

### Base de conhecimento pessoal (projeto autoral)

- Base em **Obsidian** que mapeia as pastas de origem sem mexer nelas: uma nota por área, projeto e
  cliente, e um arquivo de regras que todo agente lê antes de trabalhar.
- **Agentes com papéis definidos**: arquivista, analista de BI e um departamento de marketing com
  editor, curadora, redator, revisor e designer.
- **Permissões por papel**: cada agente só escreve na sua parte da base; as pastas de origem ficam
  só leitura e os arquivos sensíveis são bloqueados.
- O marketing vai **da pauta ao post revisado**. Aprovar e publicar continuam comigo.
- **n8n próprio em Docker**, exposto por Cloudflare Tunnel, para as automações agendadas.

### Agentes para uma agência de social media (Intuitiva BI)

- **Base única** com os manuais da agência e uma pasta por cliente, para a voz de cada cliente ficar
  isolada e a IA não misturar informações.
- Agentes de **arquivista, estrategista de conteúdo, copywriter e revisor**, no servidor da agência,
  que apoiam a equipe sem substituí-la: aprovar, programar, publicar e falar com o cliente continuam
  humanos.
- **App web** em que a equipe define a persona de cada agente e marca, na esteira de processos, onde
  cabe automação.
- **Recepcionista no Telegram** que anota as ideias da equipe, com transcrição de áudio local, e um
  **conector próprio com o ClickUp**, com escrita limitada por papel.
