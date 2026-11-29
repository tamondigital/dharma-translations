// tiedy theme — behaviour of the shared chrome (markup contract: README.md). Load with `defer` from every page;
// light / dark and text size follow the system and the browser; the page offers no controls of its own.
(() => {
  // phone menu: the menu button opens the nav as a panel; Escape, a tap outside or a link closes it
  const head = document.querySelector(".site-head"), btn = head && head.querySelector(".menu-toggle");
  if (btn) {
    const set = (open, focusBack) => {
      head.classList.toggle("menu-open", open);
      btn.setAttribute("aria-expanded", String(open));
      if (!open && focusBack) btn.focus();
    };
    btn.addEventListener("click", () => set(btn.getAttribute("aria-expanded") !== "true"));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && head.classList.contains("menu-open")) set(false, true); });
    document.addEventListener("click", (e) => { if (head.classList.contains("menu-open") && !head.contains(e.target)) set(false); });
    head.querySelectorAll("nav a").forEach((a) => a.addEventListener("click", () => set(false)));
    matchMedia("(min-width: 641px)").addEventListener("change", (m) => { if (m.matches) set(false); });
  }
  // 目次: highlight the entry of the section being read — the last listed heading scrolled past the top band
  // (every .toc on the page, rail or menu)
  const links = [...document.querySelectorAll(".toc a[href^='#']")];
  const targets = [...new Set(links.map((l) => l.hash.slice(1)))].map((id) => document.getElementById(id)).filter(Boolean);
  if (targets.length) {
    let ticking = false;
    const mark = () => {
      ticking = false;
      const band = 120;
      let cur = null;
      for (const el of targets) { if (el.getBoundingClientRect().top <= band) cur = el.id; else break; }
      links.forEach((l) => l.classList.toggle("on", l.hash.slice(1) === cur));
    };
    targets.sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(mark); } }, { passive: true });
    addEventListener("resize", mark);
    mark();
  }
})();
