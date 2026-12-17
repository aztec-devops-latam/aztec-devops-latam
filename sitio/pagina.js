"use strict";
const $ = (s) => document.querySelector(s),
  all = (s) => Array.from(document.querySelectorAll(s));
const cfg = document.body.dataset,
  search = $("#search"),
  toc = $("#toc"),
  player = $("video"),
  modal = $("dialog");
const host = location.hostname,
  guess = host.endsWith(".github.io")
    ? host.split(".")[0] + "/" + location.pathname.split("/")[1]
    : "";
const github = cfg.gh || guess;
if (/^[\w-]+\/[\w.-]+$/.test(github))
  all(".git").forEach((a) => {
    a.hidden = false;
    a.href =
      "https://github.com/" +
      github +
      (a.dataset.file
        ? "/blob/main/fundamentos/01-shebang/" + a.dataset.file
        : "");
  });
all(".compare button").forEach(
  (btn, i) =>
    (btn.onclick = () => {
      all(".compare button").forEach((b) =>
        b.setAttribute("aria-pressed", String(b === btn)),
      );
      $("#first").hidden = !i;
      $("#exit").textContent = i ? "→ 0" : "→ −1 ENOEXEC";
      $("#exit").style.color = i ? "var(--a)" : "";
      $("#explain").textContent = i
        ? "El kernel reconoce la primera línea y carga Bash."
        : "Bash interpreta el archivo tras el error del kernel.";
    }),
);
if (cfg.src) player.src = cfg.src;
if (cfg.src || cfg.yt) $("#play").hidden = false;
else {
  $("#play").remove();
  $(".buttons a").textContent = "Explorar comandos ↓";
}
all("[data-at]").forEach((b) => {
  b.disabled = !(cfg.src || cfg.yt);
  if (!b.disabled)
    b.title = "Reproducir desde " + (b.textContent.trim() || "el comienzo");
  b.onclick = () => {
    modal.showModal();
    if (cfg.src) {
      player.hidden = false;
      player.currentTime = +b.dataset.at;
      player.play().catch(() => {});
    } else {
      const video = document.createElement("iframe");
      video.allowFullscreen = true;
      video.allow = "autoplay; encrypted-media; picture-in-picture";
      video.title = document.title;
      video.src =
        "https://www.youtube-nocookie.com/embed/" +
        cfg.yt +
        "?autoplay=1&start=" +
        b.dataset.at;
      $("#embed").replaceChildren(video);
    }
  };
});
modal.onclose = () => {
  player.pause();
  $("#embed").replaceChildren();
};
all(".copy").forEach(
  (b) =>
    (b.onclick = async () => {
      let ok = true;
      const el = b.nextElementSibling;
      try {
        await navigator.clipboard.writeText(el.textContent.trimEnd());
      } catch {
        const range = document.createRange(),
          sel = getSelection();
        range.selectNodeContents(el);
        sel.removeAllRanges();
        sel.addRange(range);
        try {
          ok = document.execCommand("copy");
        } catch {
          ok = false;
        }
        if (ok) sel.removeAllRanges();
      }
      b.textContent = ok ? "Copiado ✓" : "Seleccionado";
      setTimeout(() => (b.textContent = "Copiar"), 1700);
    }),
);
let current,
  items = [];
function fold(s) {
  return s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
}
function mark() {
  const active =
    items.filter(([sec]) => sec.getBoundingClientRect().top <= 128).pop() ||
    items[0];
  items.forEach((pair) =>
    pair === active
      ? pair[1].setAttribute("aria-current", "location")
      : pair[1].removeAttribute("aria-current"),
  );
}
function filter() {
  const key = fold(search.value.trim());
  toc.replaceChildren();
  items = [];
  current.querySelectorAll("section").forEach((sec) => {
    sec.hidden = !fold(sec.textContent).includes(key);
    if (sec.hidden) return;
    const full = fold(sec.querySelector("h2").textContent).includes(key);
    sec
      .querySelectorAll(".cue")
      .forEach((p) => (p.hidden = !full && !fold(p.textContent).includes(key)));
    const a = document.createElement("a");
    a.textContent = sec.dataset.title;
    a.href = "#" + sec.id;
    toc.append(a);
    items.push([sec, a]);
  });
  $("#none").hidden = !!items.length;
  mark();
}
const mobile = matchMedia("(max-width:900px)");
$("details").open = !mobile.matches;
function route() {
  const target = document.getElementById(location.hash.slice(1));
  const next = target?.closest("article") || $("#guia");
  if (current !== next) {
    current = next;
    search.value = "";
    all("article").forEach((el) => (el.hidden = el !== next));
    all(".tabs a").forEach((el) =>
      el.hash === "#" + next.id
        ? el.setAttribute("aria-current", "page")
        : el.removeAttribute("aria-current"),
    );
  }
  if (target?.matches("section") && target.hidden) search.value = "";
  filter();
  if (mobile.matches) $("details").open = false;
  if (target)
    requestAnimationFrame(() => {
      if (target.id === "inicio") window.scrollTo(0, 0);
      else (target === next ? $("#recursos") : target).scrollIntoView();
    });
}
search.oninput = () => {
  filter();
  $("details").open = !mobile.matches;
  $("#recursos").scrollIntoView();
};
window.addEventListener("hashchange", route);
window.addEventListener("scroll", mark, { passive: true });
route();
