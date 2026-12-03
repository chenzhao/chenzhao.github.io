const library = document.querySelector("[data-media-library]");
const search = library.querySelector("[data-media-search]");
const normalizeTitle = (title) => title.normalize("NFKC").toLocaleLowerCase().replace(/\s+/g, " ").trim();
const isModifiedClick = (event) => event.ctrlKey || event.metaKey || event.shiftKey || event.altKey;
const shelves = new Map(
  Array.from(library.querySelectorAll("[data-media-shelf]"), (section) => [
    section.id,
    {
      section,
      link: library.querySelector(`[data-media-category="${section.id}"]`),
      cards: Array.from(section.querySelectorAll("[data-media-card]"), (element) => ({
        element,
        title: normalizeTitle(element.dataset.title),
      })),
      noResults: section.querySelector("[data-media-no-results]"),
      more: section.querySelector("[data-media-more]"),
    },
  ]),
);

const pageSize = 32;
let limit = pageSize;
let active;

function render() {
  const query = normalizeTitle(search.value);
  const matches = active.cards.filter((card) => card.title.includes(query));
  const visible = new Set(matches.slice(0, limit));
  for (const card of active.cards) {
    card.element.hidden = !visible.has(card);
  }
  if (active.more) {
    active.more.hidden = matches.length <= limit;
    active.noResults.hidden = matches.length > 0;
  }
  return matches;
}

function showShelf() {
  const selected = shelves.get(location.hash.slice(1)) ?? shelves.values().next().value;
  if (selected !== active) {
    search.value = "";
    limit = pageSize;
    active = selected;
  }
  for (const shelf of shelves.values()) {
    shelf.section.hidden = shelf !== active;
    if (shelf === active) {
      shelf.link.setAttribute("aria-current", "location");
    } else {
      shelf.link.removeAttribute("aria-current");
    }
  }
  search.hidden = active.cards.length === 0;
  render();
}

for (const shelf of shelves.values()) {
  shelf.link.addEventListener("click", (event) => {
    if (isModifiedClick(event)) return;
    event.preventDefault();
    if (location.hash !== shelf.link.hash) {
      history.pushState(null, "", shelf.link.hash);
      showShelf();
    }
  });
  shelf.more?.addEventListener("click", () => {
    const nextIndex = limit;
    limit += pageSize;
    const matches = render();
    matches[nextIndex]?.element.querySelector("a")?.focus();
  });
}

for (const link of library.querySelectorAll("[data-media-review]")) {
  const dialog = document.getElementById(link.dataset.mediaReview);
  if (typeof dialog?.showModal !== "function") continue;
  link.setAttribute("aria-haspopup", "dialog");
  link.setAttribute("aria-controls", dialog.id);
  link.addEventListener("click", (event) => {
    if (isModifiedClick(event)) return;
    event.preventDefault();
    dialog.showModal();
  });
}

for (const cover of library.querySelectorAll(".media-cover img")) {
  cover.addEventListener("error", () => { cover.hidden = true; });
  if (cover.complete && !cover.naturalWidth) cover.hidden = true;
}

search.addEventListener("input", () => {
  limit = pageSize;
  render();
});
window.addEventListener("hashchange", showShelf);
library.dataset.enhanced = "";
showShelf();
