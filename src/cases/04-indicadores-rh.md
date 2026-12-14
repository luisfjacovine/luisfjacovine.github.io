---
slug: indicadores-rh
titulo: Indicadores de RH para uma empresa de engenharia
resumo: >-
  Painel de RH com Turnover, HeadCount, Absenteísmo e custo médio de hora extra, atualizado
  automaticamente e com drill-down por unidade.
frente: BI
contexto: Consultoria de BI
capa_numero: "Turnover · HeadCount"
capa_rotulo: "Absenteísmo e custo de hora extra"
capa: img/indicadores-rh/indicadores-gerais.webp
imagens:
  - src: img/indicadores-rh/indicadores-gerais.webp
    legenda: Indicadores gerais de salários, quadro de funcionários e horas extras por mês (valores ocultos).
  - src: img/indicadores-rh/composicao-folha.webp
    legenda: Composição da folha, principais gastos, folha × faturamento e custo médio por colaborador (valores ocultos).
ordem: 4
stack: [Power BI, DAX, Power Query, Excel]
---

## O problema

O RH precisava acompanhar rotatividade, quadro de pessoal, faltas e o custo das horas extras sem
montar esses números à mão a cada mês, e sem conseguir comparar as unidades.

## O que eu fiz

- Modelei no Power BI as bases de **folha de pagamento** e de **contratações e benefícios**.
- Criei em DAX as medidas de **Turnover, HeadCount, Absenteísmo e custo médio de hora extra**.
- Deixei a **atualização automática** e o **drill-down por unidade**.

## Resultado

Um painel único de RH, atualizado sem trabalho manual, em que a gestão compara os indicadores entre
as unidades.
