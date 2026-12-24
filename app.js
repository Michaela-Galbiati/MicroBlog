"use strict";
const STORAGE = "microblog-editorial-session-v1";
const validIds = new Set(["probioticos","vacinas","higiene-das-maos","burnout","antibioticos"]);
const validCategories = new Set(["all","mente","prevencao","cuidados"]);
const normalize = (text) => text.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().trim();

function readState() {
  try {
    const state = JSON.parse(sessionStorage.getItem(STORAGE) || "{}");
    return {
      marked: new Set(Array.isArray(state.marked) ? state.marked.filter(id => validIds.has(id)) : []),
      category: validCategories.has(state.category) ? state.category : "all",
      query: typeof state.query === "string" ? state.query.slice(0, 100) : "",
    };
  } catch {
    return { marked: new Set(), category: "all", query: "" };
  }
}

let state = readState();
function persist() {
  try {
    sessionStorage.setItem(STORAGE, JSON.stringify({marked: [...state.marked], category: state.category, query: state.query}));
  } catch {
    // Current page remains usable if browser storage is unavailable.
  }
}

const view = document.querySelector("[data-view]")?.dataset.view;
const cards = [...document.querySelectorAll(".card[data-id]")];
const search = document.querySelector("#query");
const category = document.querySelector("#category");
const result = document.querySelector("#result");
const clearMarks = document.querySelector("#clear-marks");
const empty = document.querySelector("#empty");
const saves = [...document.querySelectorAll("[data-save]")];

function render() {
  let count = 0;
  cards.forEach(card => {
    const matches = view === "marked" ? state.marked.has(card.dataset.id)
      : normalize(card.dataset.title).includes(normalize(state.query)) && (state.category === "all" || card.dataset.category === state.category);
    card.hidden = !matches;
    if (matches) count++;
  });
  if (result) result.textContent = count === 0
    ? view === "marked" ? "Nenhuma pauta marcada." : "Nenhuma pauta encontrada. Altere os filtros."
    : count === 1 ? "1 pauta disponível." : `${count} pautas disponíveis.`;
  if (empty) empty.hidden = count !== 0;
  saves.forEach(button => {
    const marked = state.marked.has(button.dataset.save);
    button.setAttribute("aria-pressed", String(marked));
    button.textContent = marked ? "Desmarcar pauta" : "Marcar pauta";
    button.setAttribute("aria-label", `${marked ? "Desmarcar" : "Marcar"} pauta: ${button.dataset.title}`);
    button.hidden = false;
  });
  if (clearMarks) { clearMarks.hidden = false; clearMarks.disabled = state.marked.size === 0; }
}
saves.forEach(button => button.addEventListener("click", () => {
  const id = button.dataset.save;
  if (state.marked.has(id)) state.marked.delete(id); else state.marked.add(id);
  persist();
  render();
  if (view === "marked" && button.closest(".card")?.hidden) {
    const next = document.querySelector(".card:not([hidden]) [data-save]") || document.querySelector(".empty a");
    next?.focus();
  }
}));
if (search && category) {
  function applyRequestedCategory() {
    const requested = location.hash.slice(1);
    if (requested && validCategories.has(requested)) {
      state.category = requested; state.query = ""; persist();
      history.replaceState(null, "", location.pathname + location.search);
      search.value = state.query; category.value = state.category; render();
    }
  }
  applyRequestedCategory();
  window.addEventListener("hashchange", applyRequestedCategory);
  search.value = state.query;
  search.maxLength = 100;
  category.value = state.category;
  search.addEventListener("input", () => { state.query = search.value.slice(0, 100); persist(); render(); });
  category.addEventListener("change", () => { state.category = category.value; persist(); render(); });
  document.querySelector("#clear").addEventListener("click", () => {
    state.query = ""; state.category = "all"; search.value = ""; category.value = "all"; persist(); render(); search.focus();
  });
  document.querySelector(".controls").hidden = false;
}
if (clearMarks) clearMarks.addEventListener("click", () => {
  state.marked.clear(); persist(); render(); document.querySelector(".empty a")?.focus();
});
// Restore current session state when navigating backward/forward from browser cache.
window.addEventListener("pageshow", () => {
  state = readState();
  if (search && category) { search.value = state.query; category.value = state.category; }
  render();
});
render();
