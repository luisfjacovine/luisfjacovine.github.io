---
slug: agentes-de-ia
titulo: Agentes de IA dentro de uma agência de social media
resumo: >-
  Uma base de conhecimento única e um time de agentes de IA com nome, persona e papel definido,
  que apoiam a equipe de uma agência sem misturar a voz dos clientes. A aprovação continua humana.
frente: IA
contexto: Intuitiva BI · projeto com uma agência
periodo: "2026"
capa: img/agentes-agencia/escritorio.webp
ordem: 5
stack: [Agentes de IA, LLMs, Obsidian, Python, React, Next.js, Docker, Linux, Telegram, Whisper, API do ClickUp, Git]
fluxo_titulo: Como funciona
fluxo:
  - titulo: Ideias e pedidos
    detalhe: Chegam pelo Telegram, com áudio transcrito no próprio servidor.
  - titulo: Base de conhecimento
    detalhe: Manuais da agência e uma pasta por cliente, sincronizadas por Git com o Obsidian da equipe.
  - titulo: Agentes com papéis
    detalhe: Cada agente carrega só a pasta do cliente em que está trabalhando.
  - titulo: ClickUp
    detalhe: Conector próprio, com escrita limitada por papel e sem apagar nem mover nada.
  - titulo: Aprovação humana
    detalhe: Aprovar, programar, publicar e falar com o cliente continuam com as pessoas.
imagens:
  - src: img/agentes-agencia/escritorio.webp
    legenda: >-
      O app da equipe: cada agente tem nome, persona, papel e ferramentas, e as vagas abertas mostram
      onde ainda não há agente. Nomes da agência e das pessoas ocultos.
  - src: img/agentes-agencia/mapa-base.webp
    legenda: >-
      Mapa da base de conhecimento, gerado a partir dos links entre as notas: os posts publicados da
      cliente piloto ligados ao perfil e à voz dela, e os manuais e os agentes no outro núcleo.
---

## O problema

Uma agência de social media queria usar IA para escrever a primeira versão da copy dos posts. Mesmo
com as conversas separadas por cliente, **a IA misturava informações e padrões de clientes
diferentes**. O conhecimento estava espalhado entre ClickUp, Drive, WhatsApp, formulários, Figma e
PDFs, e cada sessão de IA precisava reaprender o cliente. O maior risco era padronizar as vozes,
quando o diferencial da agência é o post parecer escrito pela própria pessoa.

## Princípios

- **A voz de cada cliente fica isolada:** o agente carrega só a pasta daquele cliente.
- **Nada inventado:** o que falta vira pergunta para a equipe.
- **Os agentes apoiam o time, não o substituem:** nenhum agente publica, programa post ou fala com
  cliente, e as sócias aprovam tudo.

## O que eu fiz

- **Base de conhecimento em Obsidian** com os quatro manuais da agência convertidos em notas, uma
  pasta por cliente e a cliente piloto com 150 posts publicados importados do ClickUp. Ela fica
  sincronizada por Git entre o servidor da agência e o Obsidian da equipe.
- **Agentes com papéis definidos:** arquivista e estrategista de conteúdo em uso; copywriter e
  revisor em teste. As personas foram escolhidas pelas sócias.
- **App da equipe:** um escritório visual em que as sócias desenham a persona de cada agente (nome,
  jeito de falar, bonequinho em pixel e modelo de IA) e marcam, na esteira de processos, onde cabe
  automação. As etapas "sempre humanas" (aprovar, programar, publicar e falar com o cliente) não
  podem ser automatizadas.
- **Recepcionista no Telegram**, com modelos gratuitos: só anota as ideias da equipe na caixa de
  entrada. O áudio é transcrito pelo Whisper no próprio servidor, sem sair dele.
- **Conector próprio do ClickUp:** escrita só por papel (pauta, copy, comentário e status até "em
  revisão interna"), sem apagar nem mover tarefas.

A arquitetura nasceu da minha [base de conhecimento pessoal](../super-cerebro/), adaptada para
vários clientes.
