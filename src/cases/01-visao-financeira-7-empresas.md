---
slug: visao-financeira-7-empresas
titulo: Visão financeira única para 7 empresas e 5 ERPs
resumo: >-
  Projeto de dados de ponta a ponta para um grupo com 7 CNPJs e 5 ERPs diferentes:
  plano de contas unificado, pipeline em camadas e Power BI com DRE, fluxo de caixa e vendas.
frente: BI
contexto: Consultoria de BI
capa_numero: "5 ERPs → 1"
capa_rotulo: "7 empresas numa visão financeira só"
capa: img/visao-financeira-7-empresas/dre-resumida.webp
imagens:
  - src: img/visao-financeira-7-empresas/dre-resumida.webp
    legenda: DRE resumida com realizado, orçado e análise vertical, ao lado do preço médio de compra, venda e margem (valores ocultos).
  - src: img/visao-financeira-7-empresas/fluxo-de-caixa.webp
    legenda: Fluxo de caixa mensal por natureza, do saldo inicial ao saldo final acumulado (valores ocultos).
  - src: img/visao-financeira-7-empresas/aging-a-pagar.webp
    legenda: Aging de contas a pagar, com vencidos e a vencer por semana e faixas de atraso (valores ocultos).
ordem: 1
stack: [Power BI, DAX, SQL, Python, Pentaho, PowerShell]
fluxo_titulo: Arquitetura do pipeline
fluxo:
  - titulo: 5 ERPs on-premise
    detalhe: 7 empresas, cada uma com seu sistema e seus cadastros.
  - titulo: Stage (Bronze)
    detalhe: Extração completa e cargas incrementais, sem impacto nos sistemas.
  - titulo: Camada tratada (Silver)
    detalhe: SQL e Python padronizam cada fonte num modelo dimensional único.
  - titulo: Orquestração
    detalhe: Pentaho agenda; PowerShell confere a atualização do Power BI pela API, com retentativa e alerta.
  - titulo: Power BI
    detalhe: DRE, Fluxo de Caixa, RFV, Comodatos e Vendas, com comparação entre unidades.
---

## O problema

Cada uma das 7 empresas do grupo rodava num ERP diferente (5 sistemas on-premise), com cadastros e
plano de contas próprios. Os dados não batiam entre as unidades, e a visão gerencial dependia de
relatórios montados à mão.

## O que eu fiz

- Estruturei com a diretoria um **plano de contas unificado**, para que a análise financeira tivesse o
  mesmo significado em todas as unidades.
- Montei a **camada Stage (Bronze)**, com extração completa e cargas incrementais automatizadas, sem
  impacto nos sistemas operacionais.
- Desenvolvi o tratamento e a padronização de cada fonte em **SQL e Python (camada Silver)**,
  consolidando schemas diferentes num modelo dimensional único.
- Orquestrei o pipeline no **Pentaho Data Integration**, com scripts em PowerShell que validam a
  atualização do Power BI pela API, tentam de novo quando falha e avisam por e-mail.

## Resultado

Cinco páginas no Power BI (DRE, Fluxo de Caixa, RFV, Comodatos e Vendas), com drill-down comparativo
entre as unidades. Os relatórios manuais deixaram de existir e a gestão passou a decidir com dados
atualizados em tempo quase real.
