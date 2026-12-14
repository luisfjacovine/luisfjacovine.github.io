---
slug: central-copa-draft
titulo: "Central da Copa Draft: o campeonato com robô próprio"
resumo: >-
  Campeonato de futebol virtual entre amigos com site próprio de estatísticas, robô que registra as
  partidas com gamepad virtual e IA de visão, banco MySQL, publicação automática e painel no Power BI.
frente: Automação
contexto: Projeto autoral
capa: img/central-copa-draft/inicio.webp
capa_numero: "BagreBot"
capa_rotulo: "o robô que registra as partidas"
ordem: 9
stack: [Python, JavaScript, HTML, CSS, MySQL, Visão computacional, Power BI]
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
imagens:
  - src: img/central-copa-draft/inicio.webp
    legenda: >-
      Página inicial: os jogos da rodada com o destaque de cada partida e a classificação, com as zonas
      de semifinal e playoffs. Os apelidos dos participantes estão ocultos.
  - src: img/central-copa-draft/scout.webp
    legenda: >-
      Scout avançado: gráfico de dispersão que cruza duas métricas à escolha (aqui, gols e taxa de
      conversão), com filtro de jogos mínimos e cor por time.
  - src: img/central-copa-draft/jogador.webp
    legenda: >-
      Perfil do jogador: gols, assistências, participações, rating médio, minutos e jogos, com um radar
      de performance por fundamento.
---

## O que é

Um campeonato de futebol virtual entre amigos, já na quarta temporada, com um site próprio de
estatísticas e um robô, o **BagreBot**, que cuida do registro das partidas.

## O que eu fiz

- **BagreBot**, em Python: controla o jogo por um **gamepad virtual** e usa **IA de visão** para
  registrar as partidas.
- **Banco MySQL** com partidas e resultados.
- **Publicação automática**: o site lê arquivos JSON gerados a partir do banco.
- Rotinas para os casos especiais: corrigir uma partida, lançar uma partida manualmente e montar o
  mata-mata.
- **Painel do campeonato no Power BI**.

## O site

- **Início, classificação e rodadas**, com o destaque de cada partida e as zonas de semifinal e
  playoffs.
- **220 jogadores e 11 times**, cada jogador com perfil próprio: gols, assistências, participações,
  rating médio, minutos e um radar de performance.
- **Rankings e scout avançado** por ataque, criação, defesa, goleiros, físico e disciplina, com um
  gráfico de dispersão para cruzar duas métricas.
- **Comparador de jogadores**, consulta à base de jogadores do jogo e **auditoria do save** do jogo.
