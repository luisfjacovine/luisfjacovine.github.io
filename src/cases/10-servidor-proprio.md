---
slug: servidor-proprio-docker
titulo: Servidor próprio com Docker e Cloudflare Tunnel
resumo: >-
  Servidor em casa com Windows Server e uma VM Ubuntu no Hyper-V, rodando n8n, bancos de dados,
  Metabase e Nextcloud em Docker, cada aplicação exposta por um Cloudflare Tunnel próprio.
frente: Infra
contexto: Intuitiva BI
periodo: desde 2024
capa: img/servidor-proprio-docker/arquitetura.svg
capa_numero: "6 contêineres"
capa_rotulo: "em Docker, cada um com seu túnel"
ordem: 10
stack: [Windows Server, Hyper-V, Ubuntu Server, Docker, Portainer, n8n, MySQL, SQL Server, Metabase, Nextcloud, Cloudflare Tunnel]
diagrama:
  src: img/servidor-proprio-docker/arquitetura.svg
  alt: >-
    Diagrama: o navegador acessa a Cloudflare, que leva por túneis próprios a quatro aplicações num
    servidor em casa (Windows Server com Hyper-V, máquina virtual Ubuntu e Docker com seis contêineres).
  legenda: >-
    Do navegador ao contêiner: cada aplicação publicada tem seu túnel da Cloudflare, e os bancos ficam
    sem túnel. O n8n grava as métricas de Instagram no MySQL, e o Metabase lê o histórico do SSI no
    SQL Server.
---

## Por quê

Um lugar próprio para rodar automações, bancos e painéis o dia todo, e para aprender na prática a
infraestrutura que fica por trás dos projetos de dados.

## O que eu fiz

- Host com **Windows Server 2016** e uma **VM Ubuntu Server** no Hyper-V.
- Aplicações em **contêineres Docker**, administradas pelo **Portainer**: n8n, MySQL, SQL Server,
  Metabase e Nextcloud.
- Cada aplicação sai para a internet por um **Cloudflare Tunnel** próprio.

## O que roda nele

- O **pipeline diário de métricas de Instagram** dos clientes de uma agência: o n8n coleta os dados
  pela Meta Graph API, grava em MySQL e alimenta um relatório no Power BI.
- O [painel do meu SSI do LinkedIn](../painel-ssi-linkedin/) no Metabase, que lê os dados gravados no SQL Server.
- Uma **nuvem privada com Nextcloud**, meu primeiro projeto com Docker (2024).
