---
slug: precos-erp-autopecas
titulo: Atualização automática de preços num ERP de autopeças
resumo: >-
  A cada nota fiscal de compra, as tabelas de preço (cotação, parcelado e à vista) se atualizam
  sozinhas no ERP, com o Pentaho orquestrando Python, Selenium e SQL: metade do tempo e 6 meses sem erros.
frente: Automação
contexto: Projeto freelance
periodo: "2025"
capa: img/precos-erp-autopecas/job-geral.webp
capa_numero: "−50%"
capa_rotulo: "no tempo de atualização de preços"
ordem: 6
stack: [Pentaho Data Integration, Python, Selenium, SQL, API REST, ERP SIGE Cloud]
metricas:
  - nome: Tempo da atualização
    valor: "−50%"
  - nome: Operação sem erros
    valor: 6 meses
  - nome: Primeira versão pronta em
    valor: "< 8 h"
fluxo:
  - titulo: Extração da API
    detalhe: Um loop no Pentaho percorre a API paginada do ERP e grava os produtos num banco SQL local.
  - titulo: Download
    detalhe: Python com Selenium baixa a tabela de preços principal do ERP.
  - titulo: Formatação
    detalhe: O arquivo vai para a pasta do projeto, no padrão de importação do sistema.
  - titulo: Comparação
    detalhe: Os preços são recalculados a partir do banco, e só os produtos que mudaram seguem adiante.
  - titulo: Upload
    detalhe: O Selenium sobe no ERP apenas os produtos com preço alterado.
  - titulo: Log e aviso
    detalhe: A execução é registrada em log, e um e-mail avisa a conclusão.
links:
  - texto: Post com o vídeo no LinkedIn
    url: https://www.linkedin.com/posts/dadosbi-luisfjacovine_fala-rede-passando-aqui-pra-mostrar-uma-ugcPost-7353158280447148032-idEU/
  - texto: "Artigo: loop no Pentaho para APIs paginadas"
    url: https://www.linkedin.com/pulse/loop-pentaho-padr%C3%A3o-para-extra%C3%A7%C3%A3o-de-apis-com-luis-fernando-jacovine-qulqf/
video:
  src: img/precos-erp-autopecas/demonstracao.mp4
  poster: img/precos-erp-autopecas/demonstracao.webp
  legenda: >-
    A automação rodando: download da tabela, formatação, comparação dos preços, upload só dos produtos
    alterados e e-mail de conclusão.
imagens:
  - src: img/precos-erp-autopecas/job-geral.webp
    legenda: >-
      O job geral no Pentaho, executado com sucesso de ponta a ponta: produtos, download e cópia da
      tabela, sincronização de preços, triagem, upload e monitoramento.
  - src: img/precos-erp-autopecas/job-extracao.webp
    legenda: >-
      O job de extração: limpa a tabela, cria a variável do loop e percorre a API página a página até
      não haver mais produtos.
  - src: img/precos-erp-autopecas/chamada-api.webp
    legenda: >-
      O passo que chama a API: a URL usa a variável do loop para pedir a próxima página de produtos.
---

## O problema

Numa loja de autopeças, toda nota fiscal de compra mudava o custo dos itens. O responsável atualizava
os preços de venda à mão e depois recalculava as margens para refazer as tabelas de preço (cotação,
parcelado e à vista). Era um trabalho repetitivo, cheio de cliques e fácil de errar.

## O que eu fiz

- Um **job no Pentaho Data Integration** que orquestra a rotina de ponta a ponta, chamando scripts em
  Python e consultas SQL.
- **Extração pela API do ERP** com um loop que percorre as páginas e sabe a hora de parar: quando o
  cadastro cresce, não é preciso mexer no código. Expliquei o padrão
  [num artigo no LinkedIn](https://www.linkedin.com/pulse/loop-pentaho-padr%C3%A3o-para-extra%C3%A7%C3%A3o-de-apis-com-luis-fernando-jacovine-qulqf/).
- **Python com Selenium** para baixar a tabela de preços do ERP e, no fim, subir só os produtos
  alterados.
- **Recálculo em SQL** e comparação com a tabela original, filtrando apenas os itens que realmente
  mudaram.
- **Log de cada execução** e e-mail de conclusão.

## Resultado

- 50% menos tempo na atualização de preços, sem o erro humano da digitação.
- 6 meses rodando sem erros. Depois disso, ajustei os steps numa manutenção.
- A primeira versão ficou pronta em menos de 8 horas, e o tempo economizado pagou o projeto em
  poucos dias.
