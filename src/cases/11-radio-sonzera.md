---
slug: radio-sonzera
titulo: "Rádio Sonzera: todo mundo ouvindo a mesma música no mesmo segundo"
resumo: >-
  Rádio online sincronizada para uma playlist colaborativa, publicada no Cloudflare Pages, com
  contador de ouvintes num Worker e a playlist atualizada por script Python.
frente: Web
contexto: Projeto autoral
capa_numero: "Ao vivo"
capa_rotulo: "todos na mesma música, no mesmo segundo"
capa: img/radio-sonzera/radio.webp
imagens:
  - src: img/radio-sonzera/radio.webp
    legenda: A rádio no ar, com a música atual, o contador de ouvintes e as últimas tocadas.
ordem: 11
stack: [JavaScript, Python, Cloudflare Pages, Cloudflare Workers]
links:
  - texto: Ouvir a rádio
    url: https://radio-sonzera.pages.dev/
fluxo:
  - titulo: Playlist colaborativa
    detalhe: Exportada da plataforma de streaming.
  - titulo: Script Python
    detalhe: Atualiza a lista de músicas da rádio.
  - titulo: Cloudflare Pages
    detalhe: Site estático com o player sincronizado.
  - titulo: Cloudflare Worker
    detalhe: Contador de ouvintes em tempo real.
---

## A ideia

Transformar uma playlist colaborativa numa rádio de verdade: quem entra escuta a mesma música, no
mesmo segundo, que todo mundo que já está ouvindo.

## O que eu fiz

- Site estático no **Cloudflare Pages** com o player sincronizado.
- **Contador de ouvintes** num **Cloudflare Worker**.
- Atualização da playlist por **script em Python**: exporto a playlist, rodo o script e publico.
