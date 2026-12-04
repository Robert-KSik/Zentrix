/* ==========================================================
   ZENTRIX (Django version): small browser-side touches only.
   All the data and pages now come from Django, so this file
   only handles: theme toggle, mobile menu, scroll effects,
   reveal animations, the typed hero code, and toasts.
   ========================================================== */

document.addEventListener("DOMContentLoaded", () => {
  setupTheme();
  setupNav();
  setupScrollEffects();
  observeReveals();
  typeHeroCode();
  setupToasts();
});

/* ---------- Theme ---------- */
function setupTheme() {
  const btn = document.querySelector(".theme-toggle");
  if (!btn) return;
  btn.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "light" ? "dark" : "light";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("zentrix-theme", next); } catch (e) {}
  });
}

/* ---------- Mobile menu ---------- */
function setupNav() {
  const toggle = document.querySelector(".nav-toggle");
  const links = document.querySelector(".nav-links");
  if (!toggle || !links) return;
  const set = (open) => {
    links.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", open);
  };
  toggle.addEventListener("click", () => set(!links.classList.contains("open")));
  links.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") set(false); });
  document.addEventListener("click", (e) => { if (!e.target.closest(".nav")) set(false); });
}

/* ---------- Header shadow + back-to-top button ---------- */
function setupScrollEffects() {
  const header = document.getElementById("site-header");
  const top = document.createElement("button");
  top.className = "icon-btn to-top";
  top.setAttribute("aria-label", "Back to top");
  top.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
  top.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  document.body.appendChild(top);

  const onScroll = () => {
    header.classList.toggle("scrolled", window.scrollY > 8);
    top.classList.toggle("show", window.scrollY > 600);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}

/* ---------- Fade-in on scroll ---------- */
function observeReveals() {
  const els = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    els.forEach((el) => el.classList.add("is-visible"));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  els.forEach((el) => io.observe(el));
}

/* ---------- Typed code in the hero ---------- */
function typeHeroCode() {
  const el = document.getElementById("typed-code");
  if (!el) return;
  const full = [
    '<span class="tk-com"># your journey on zentrix</span>',
    '<span class="tk-key">def</span> <span class="tk-fn">become_developer</span>(you):',
    '    you.<span class="tk-fn">learn</span>(<span class="tk-str">"HTML, CSS, JavaScript"</span>)',
    '    you.<span class="tk-fn">learn</span>(<span class="tk-str">"Python, Django, SQL"</span>)',
    '    <span class="tk-key">while</span> you.curious:',
    '        you.<span class="tk-fn">build</span>(you.<span class="tk-fn">imagine</span>())',
    '    <span class="tk-key">return</span> <span class="tk-str">"developer 🚀"</span>'
  ].join("\n");
  const caret = '<span class="caret"></span>';
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { el.innerHTML = full + caret; return; }

  let i = 0;
  const tick = () => {
    if (i >= full.length) { el.innerHTML = full + caret; return; }
    if (full[i] === "<") i = full.indexOf(">", i) + 1;
    else if (full[i] === "&") i = full.indexOf(";", i) + 1;
    else i++;
    el.innerHTML = full.slice(0, i) + caret;
    setTimeout(tick, full[i - 1] === "\n" ? 140 : 22);
  };
  setTimeout(tick, 500);
}

/* ---------- Toasts (Django messages + data-toast buttons) ---------- */
function showToast(text) {
  let t = document.querySelector(".toast");
  if (!t) {
    t = document.createElement("div");
    t.className = "toast";
    t.setAttribute("role", "status");
    document.body.appendChild(t);
  }
  t.textContent = text;
  void t.offsetWidth;
  t.classList.add("show");
  clearTimeout(showToast.timer);
  showToast.timer = setTimeout(() => t.classList.remove("show"), 3600);
}

function setupToasts() {
  const msg = document.querySelector("#django-messages span");
  if (msg) showToast(msg.textContent);
  document.querySelectorAll("[data-toast]").forEach((b) =>
    b.addEventListener("click", () => showToast(b.dataset.toast)));
}
