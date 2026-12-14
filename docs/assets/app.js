// Filtro dos projetos por frente. Sem JavaScript, todos os cards aparecem.
document.addEventListener("DOMContentLoaded", () => {
  const botoes = document.querySelectorAll(".filtro");
  const cards = document.querySelectorAll(".card");
  botoes.forEach((botao) => {
    botao.addEventListener("click", () => {
      const alvo = botao.dataset.filtro;
      botoes.forEach((b) => {
        const ativo = b === botao;
        b.classList.toggle("ativo", ativo);
        b.setAttribute("aria-pressed", String(ativo));
      });
      cards.forEach((card) => {
        card.hidden = alvo !== "todos" && card.dataset.frente !== alvo;
      });
    });
  });
});
