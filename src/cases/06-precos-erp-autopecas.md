---
slug: precos-erp-autopecas
titulo: Atualização automática de preços num ERP de autopeças
resumo: >-
  A cada nota fiscal de compra lançada no ERP, as tabelas de preço (cotação, parcelado e à vista)
  se atualizam sozinhas: metade do tempo e 6 meses sem erros.
frente: Automação
contexto: Projeto freelance
capa_numero: "−50%"
capa_rotulo: "no tempo de atualização de preços"
ordem: 6
stack: [Python, Selenium, SQL, API REST, Pentaho]
metricas:
  - nome: Tempo da atualização
    valor: "−50%"
  - nome: Operação sem erros
    valor: 6 meses
  - nome: Primeira versão pronta em
    valor: "< 8 h"
fluxo:
  - titulo: Nota fiscal de compra
    detalhe: Lançada no ERP, muda o custo dos itens.
  - titulo: API do ERP
    detalhe: Extração para um banco SQL local.
  - titulo: Recálculo
    detalhe: Só dos itens que mudaram.
  - titulo: Selenium
    detalhe: Baixa e sobe a tabela de preços no ERP.
---

## O problema

Cada compra mudava o custo dos itens, e as tabelas de preço (cotação, parcelado e à vista) precisavam
ser refeitas no ERP.

## O que eu fiz

- Extração dos dados pela **API do ERP** para um **banco SQL local**.
- **Recálculo dos preços só dos itens que mudaram**.
- Download e upload da tabela de preços no ERP com **Selenium**.
- A primeira versão ficou pronta em menos de 8 horas; depois **migrei a rotina para o Pentaho**.

## Resultado

O tempo da atualização de preços caiu 50%, e a rotina operou 6 meses sem erros.
