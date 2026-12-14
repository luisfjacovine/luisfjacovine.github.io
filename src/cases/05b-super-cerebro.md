---
slug: super-cerebro
titulo: "Super Cérebro: minha base de conhecimento operada por agentes de IA"
resumo: >-
  Um vault do Obsidian que mapeia meus projetos, clientes e conhecimento, operado por agentes de IA
  com papéis e permissões de escrita definidos, incluindo um departamento de marketing.
frente: IA
contexto: Projeto autoral
periodo: "2026"
capa: img/super-cerebro/mapa-base.webp
ordem: 5.5
stack: [Agentes de IA, LLMs, Obsidian, Markdown, Python, n8n, Docker, Cloudflare Tunnel]
fluxo_titulo: Como funciona
fluxo:
  - titulo: Pastas de origem
    detalhe: Projetos de BI, sites e documentos. Os agentes só leem.
  - titulo: Vault
    detalhe: Uma nota por área, projeto, cliente e tema técnico, com links entre elas.
  - titulo: Regras escritas
    detalhe: Um arquivo que todo agente lê antes de trabalhar, com quem escreve onde e o que é sigiloso.
  - titulo: Agentes
    detalhe: Cada um com seu papel e sua área de escrita, registrando o que fez na nota do projeto.
  - titulo: Aprovação
    detalhe: O que sai para fora passa por mim.
imagens:
  - src: img/super-cerebro/mapa-base.webp
    legenda: >-
      Mapa da base, gerado a partir dos links entre as notas: projetos no centro, ligados às áreas, aos
      clientes e ao conhecimento técnico, com os agentes e o departamento de marketing embaixo.
---

## Por quê

Meus projetos ficavam espalhados em dezenas de pastas: BI, sites, automações, contratos e ideias. Eu
queria um lugar em que eu e os agentes de IA pudéssemos nos orientar sem abrir tudo, e em que cada
agente soubesse o que pode ler e onde pode escrever.

## O que eu fiz

- **Vault no Obsidian** que mapeia as pastas de origem sem mexer nelas: uma nota por área, projeto,
  cliente e tema técnico, com o status, a data da última atividade e os próximos passos de cada
  projeto.
- **Regras escritas** que todo agente lê antes de trabalhar: comece pelo mapa, leia a nota do projeto
  antes de abrir a pasta dele e, ao terminar, registre o que fez.
- **Agentes com papéis definidos:** um arquivista, que mantém o vault, e um analista de BI.
- **Permissões por papel**, reforçadas nas configurações: as pastas de origem ficam só leitura, e
  chaves, credenciais e arquivos de ambiente são bloqueados.
- **Departamento de marketing** com curadora, editor-chefe, redator, revisor e designer. Os posts vão
  da ideia à pauta, ao rascunho e à revisão; só eu aprovo, e nenhum agente publica.
- **n8n próprio em Docker**, exposto por Cloudflare Tunnel, para as automações agendadas.

A mesma arquitetura, adaptada para vários clientes, virou o
[projeto de agentes de IA com uma agência](../agentes-de-ia/).
