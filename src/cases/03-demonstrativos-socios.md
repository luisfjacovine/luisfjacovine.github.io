---
slug: demonstrativos-financeiros-socios
titulo: Demonstrativos financeiros automáticos para sócios e investidores
resumo: >-
  Extração direta do ERP TOTVS RM, modelagem e ETL até o Power BI, que gera os relatórios mensais
  para sócios e investidores sem intervenção manual.
frente: BI
contexto: Consultoria de BI
capa_numero: "Zero"
capa_rotulo: "intervenção manual nos relatórios mensais"
capa: img/demonstrativos-financeiros-socios/dre-resumida.webp
imagens:
  - src: img/demonstrativos-financeiros-socios/dre-resumida.webp
    legenda: DRE resumida com EBITDA, lucro líquido e margens mês a mês (valores ocultos).
  - src: img/demonstrativos-financeiros-socios/visao-tatica.webp
    legenda: Visão tática do saldo realizado e projetado por natureza financeira (valores e contas ocultos).
ordem: 3
stack: [Power BI, DAX, TOTVS RM, SQL, ETL]
fluxo:
  - titulo: TOTVS RM
    detalhe: Jobs de extração geram arquivos .txt com os lançamentos.
  - titulo: ETL e modelagem
    detalhe: Tratamento e modelo de dados para os demonstrativos.
  - titulo: Power BI
    detalhe: Demonstrativos financeiros atualizados.
  - titulo: Relatório mensal
    detalhe: Para sócios e investidores, sem trabalho manual.
---

## O problema

Os demonstrativos financeiros que vão para sócios e investidores dependiam de exportações e ajustes
manuais a cada mês.

## O que eu fiz

- Montei a **extração direta do ERP TOTVS RM**, com jobs que geram arquivos .txt.
- Modelei os dados e construí o **ETL até o Power BI**.
- Deixei a geração dos relatórios mensais **automática, de ponta a ponta**.

## Resultado

Relatórios mensais para sócios e investidores gerados sem intervenção manual.
