---
slug: metricas-confiabilidade
titulo: Métricas de confiabilidade que medem certo
resumo: >-
  MTBF por número de série e as demais métricas de confiabilidade da manutenção, criadas em DAX
  no lugar de cálculos que mediam errado, num relatório sobre a base do GLPI.
frente: BI
contexto: Analista de dados e automações · tecnologia para mineração
periodo: "2026"
capa_numero: "MTBF"
capa_rotulo: "por número de série, em DAX"
ordem: 2
stack: [Power BI, DAX, PBIP, SQL, MySQL, GLPI]
fluxo:
  - titulo: Chamados de manutenção
    detalhe: Registrados no GLPI pela equipe de campo.
  - titulo: Cadastro de ativos
    detalhe: Equipamentos identificados pelo número de série.
  - titulo: SQL sobre o MySQL
    detalhe: Extração e cruzamento das duas bases.
  - titulo: Medidas em DAX
    detalhe: MTBF por número de série, DF, MTTR, MTTD e HMT.
  - titulo: Relatório de manutenção
    detalhe: Power BI em PBIP, para gestão e operação.
---

## O problema

O relatório de manutenção de uma operação de mineração calculava as métricas de confiabilidade de um
jeito que não refletia a realidade dos equipamentos: os números mediam errado.

## O que eu fiz

- Criei em DAX o **MTBF (tempo médio entre falhas) por número de série** dos periféricos.
- Refiz as demais métricas de confiabilidade do relatório: **DF, MTTR, MTTD e HMT**.
- Cruzei o **cadastro de ativos** com os **chamados de manutenção** do GLPI, em SQL sobre a base MySQL.
- Mantive o relatório em **PBIP**, o formato do Power BI que permite versionar o projeto em Git.

## Resultado

Métricas de confiabilidade calculadas por número de série, no lugar dos cálculos antigos, que mediam
errado. O mesmo cuidado com a origem dos números entrou nos outros relatórios da operação, conferidos
contra o GLPI.
