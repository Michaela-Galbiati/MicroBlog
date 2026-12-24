"use strict";
const cards = [...document.querySelectorAll(".card")];
const search = document.querySelector("#query");
const category = document.querySelector("#category");
const markedFilter = document.querySelector("#saved-filter");
const result = document.querySelector("#result");
const marked = new Set();
let markedOnly = false;
const normalize = (text) => text.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().trim();

function update() {
  const query = normalize(search.value);
  let count = 0;
  cards.forEach((card) => {
    const title = card.querySelector("h3").textContent;
    const matches = normalize(title).includes(query)
      && (category.value === "all" || card.dataset.category === category.value)
      && (!markedOnly || marked.has(card));
    card.hidden = !matches;
    if (matches) count++;
  });
  markedFilter.textContent = `Marcadas (${marked.size})`;
  markedFilter.setAttribute("aria-pressed", String(markedOnly));
  result.textContent = count === 0 ? "Nenhuma pauta encontrada. Altere os filtros."
    : count === 1 ? "1 pauta disponível." : `${count} pautas disponíveis.`;
}
cards.forEach((card) => {
  const button = card.querySelector(".save");
  const title = card.querySelector("h3").textContent;
  button.setAttribute("aria-label", `Marcar pauta: ${title}`);
  button.hidden = false;
  button.addEventListener("click", () => {
    if (marked.has(card)) marked.delete(card); else marked.add(card);
    const isMarked = marked.has(card);
    button.setAttribute("aria-pressed", String(isMarked));
    button.textContent = isMarked ? "Desmarcar pauta" : "Marcar pauta";
    button.setAttribute("aria-label", `${isMarked ? "Desmarcar" : "Marcar"} pauta: ${title}`);
    update();
    if (card.hidden) markedFilter.focus();
  });
});
search.addEventListener("input", update);
category.addEventListener("change", update);
markedFilter.addEventListener("click", () => { markedOnly = !markedOnly; update(); });
document.querySelector(".controls").hidden = false;
update();
