---
slug: painel-ssi-linkedin
titulo: Painel do meu Social Selling Index do LinkedIn
resumo: >-
  Coleta diária do meu SSI com Python e Selenium, gravada em SQL Server e analisada em notebooks
  Jupyter e num painel no Metabase do meu servidor.
frente: BI
contexto: Projeto pessoal
periodo: "2024–2025"
capa: img/painel-ssi-linkedin/painel.webp
capa_numero: "18 → 38"
capa_rotulo: "meu SSI em menos de três meses"
ordem: 8
stack: [Python, Selenium, SQL Server, Jupyter, Metabase, Docker]
metricas_titulo: O que os dados mostraram
metricas:
  - nome: SSI (0 a 100)
    antes: "18"
    depois: "38"
    variacao: "2,1×"
  - nome: Posição no setor
    antes: "top 87%"
    depois: "top 44%"
  - nome: Interagir com insights (pilar, até 25)
    antes: "3,1"
    depois: "11,0"
metricas_nota: >-
  Primeira e última leitura do backup do banco: 14/11/2024 e 01/02/2025, com a última leitura de cada dia (53 dias).
fluxo:
  - titulo: LinkedIn
    detalhe: O SSI, a nota diária de presença profissional.
  - titulo: Python + Selenium
    detalhe: Coleta automática todos os dias.
  - titulo: SQL Server
    detalhe: Histórico da nota e dos seus componentes.
  - titulo: Jupyter e Metabase
    detalhe: Análise em notebooks e painel no servidor próprio.
imagens:
  - src: img/painel-ssi-linkedin/painel.webp
    legenda: >-
      Painel reconstruído com os dados do backup do banco: o SSI contra as médias do setor e da rede e
      os quatro pilares, da primeira à última leitura.
---

## Por quê

Projeto pessoal para **aprender Metabase com dados reais**: o Social Selling Index (SSI), a nota que o
LinkedIn dá à presença profissional. A ideia era entender o que move a nota e ficar mais visível para
recrutadores.

## O que eu fiz

- Script em **Python com Selenium** que coleta o SSI todos os dias e grava no **SQL Server**.
- **Notebooks Jupyter** de documentação e de análise.
- **Painel no Metabase**, que lê o SQL Server, rodando em Docker no meu [servidor próprio](../servidor-proprio-docker/).

## Resultado

Em menos de três meses o SSI foi de **18 para 38** e passou a média do setor (36). A posição no setor
saiu do top 87% para o **top 44%**. O pilar que mais cresceu foi o de interação, de 3,1 para 11,0
pontos.

O servidor que hospeda o Metabase está fora do ar, então a imagem abaixo reconstrói o painel com os
dados reais do backup do banco.
