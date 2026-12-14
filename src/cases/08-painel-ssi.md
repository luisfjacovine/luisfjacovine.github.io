---
slug: painel-ssi-linkedin
titulo: Painel do meu Social Selling Index do LinkedIn
resumo: >-
  Coleta diária do meu SSI com Python e Selenium, gravada em banco SQL e analisada em notebooks
  Jupyter e num painel no Metabase do meu servidor.
frente: BI
contexto: Projeto pessoal
periodo: "2025"
capa_numero: "SSI diário"
capa_rotulo: "coletado, guardado e analisado"
ordem: 8
stack: [Python, Selenium, SQL, Jupyter, Metabase, Docker]
fluxo:
  - titulo: LinkedIn
    detalhe: O SSI, a nota diária de presença profissional.
  - titulo: Python + Selenium
    detalhe: Coleta automática todos os dias.
  - titulo: Banco SQL
    detalhe: Histórico da nota e dos seus componentes.
  - titulo: Jupyter e Metabase
    detalhe: Análise em notebooks e painel no servidor próprio.
---

## Por quê

Projeto pessoal para **aprender Metabase com dados reais**: o Social Selling Index (SSI), a nota que o
LinkedIn dá à presença profissional. A ideia era entender o que move a nota e ficar mais visível para
recrutadores.

## O que eu fiz

- Script em **Python com Selenium** que coleta o SSI todos os dias e grava num **banco SQL**.
- **Notebooks Jupyter** de documentação e de análise.
- **Painel no Metabase**, rodando em Docker no meu [servidor próprio](../servidor-proprio-docker/).

## Resultado

Coleta diária de fevereiro a julho de 2025 e um painel para acompanhar a evolução da nota.
