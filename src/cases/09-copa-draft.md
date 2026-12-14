---
slug: central-copa-draft
titulo: "Central da Copa Draft: o campeonato com robô próprio"
resumo: >-
  Campeonato de futebol virtual entre amigos com site próprio, robô que registra as partidas com
  gamepad virtual e IA de visão, banco MySQL, publicação automática e painel no Power BI.
frente: Automação
contexto: Projeto autoral
capa_numero: "BagreBot"
capa_rotulo: "o robô que registra as partidas"
ordem: 9
stack: [Python, JavaScript, MySQL, Visão computacional, Power BI]
fluxo:
  - titulo: Partida
    detalhe: Jogada no videogame.
  - titulo: BagreBot
    detalhe: Robô em Python com gamepad virtual e IA de visão que registra a partida.
  - titulo: MySQL
    detalhe: Partidas, resultados e tabela do campeonato.
  - titulo: Publicação
    detalhe: Arquivos JSON gerados do banco e site publicado automaticamente.
  - titulo: Site e Power BI
    detalhe: O site do campeonato e um painel com as estatísticas.
---

## O que é

Um campeonato de futebol virtual entre amigos, com site próprio e um robô, o **BagreBot**, que cuida
do registro das partidas.

## O que eu fiz

- **BagreBot**, em Python: controla o jogo por um **gamepad virtual** e usa **IA de visão** para
  registrar as partidas.
- **Banco MySQL** com partidas e resultados.
- **Publicação automática**: o site lê arquivos JSON gerados a partir do banco.
- Rotinas para os casos especiais: corrigir uma partida, lançar uma partida manualmente e montar o
  mata-mata.
- **Painel do campeonato no Power BI**.
