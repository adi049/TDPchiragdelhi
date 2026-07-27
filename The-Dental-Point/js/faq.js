/* ==========================================================================
   THE DENTAL POINT  —  faq.js
   Animated accordion with height transitions, category filter, deep-links.
   ========================================================================== */

(function () {
  "use strict";

  const $  = (s, c) => (c || document).querySelector(s);
  const $$ = (s, c) => Array.prototype.slice.call((c || document).querySelectorAll(s));

  const list = $("#faqList");
  if (!list) return;

  const items = $$(".faq-item", list);
  const singleOpen = list.dataset.single !== "false";

  /* ------------------------------------------------------------------
     ACCORDION
  ------------------------------------------------------------------ */
  function closeItem(item) {
    const panel = $(".faq-a", item);
    const btn = $(".faq-q", item);
    if (!panel) return;

    panel.style.height = panel.scrollHeight + "px";
    // force reflow so the transition runs from a measured height
    void panel.offsetHeight;
    panel.style.height = "0px";
    item.classList.remove("is-open");
    if (btn) btn.setAttribute("aria-expanded", "false");
  }

  function openItem(item) {
    const panel = $(".faq-a", item);
    const btn = $(".faq-q", item);
    if (!panel) return;

    item.classList.add("is-open");
    if (btn) btn.setAttribute("aria-expanded", "true");
    panel.style.height = panel.scrollHeight + "px";

    const onEnd = (e) => {
      if (e.propertyName !== "height") return;
      if (item.classList.contains("is-open")) panel.style.height = "auto";
      panel.removeEventListener("transitionend", onEnd);
    };
    panel.addEventListener("transitionend", onEnd);
  }

  function toggle(item) {
    const isOpen = item.classList.contains("is-open");
    if (singleOpen) {
      items.forEach((other) => {
        if (other !== item && other.classList.contains("is-open")) closeItem(other);
      });
    }
    isOpen ? closeItem(item) : openItem(item);
  }

  items.forEach((item, i) => {
    const btn = $(".faq-q", item);
    const panel = $(".faq-a", item);
    if (!btn || !panel) return;

    const pid = "faq-panel-" + (i + 1);
    panel.id = panel.id || pid;
    btn.setAttribute("aria-controls", panel.id);
    btn.setAttribute("aria-expanded", "false");
    panel.setAttribute("role", "region");
    panel.style.height = "0px";

    btn.addEventListener("click", () => toggle(item));

    btn.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        const openList = items.filter((it) => !it.classList.contains("is-hidden"));
        const cur = openList.indexOf(item);
        const nextIdx = e.key === "ArrowDown"
          ? (cur + 1) % openList.length
          : (cur - 1 + openList.length) % openList.length;
        const nextBtn = $(".faq-q", openList[nextIdx]);
        if (nextBtn) nextBtn.focus();
      }
    });
  });

  // Keep open panels correctly sized on resize
  let rt;
  window.addEventListener("resize", () => {
    clearTimeout(rt);
    rt = setTimeout(() => {
      items.forEach((item) => {
        if (!item.classList.contains("is-open")) return;
        const panel = $(".faq-a", item);
        if (panel) panel.style.height = "auto";
      });
    }, 180);
  });

  /* ------------------------------------------------------------------
     CATEGORY FILTER
  ------------------------------------------------------------------ */
  const cats = $$(".faq-cats button");
  if (cats.length) {
    cats.forEach((btn) => {
      btn.addEventListener("click", () => {
        const cat = btn.dataset.cat || "all";
        cats.forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");

        items.forEach((item) => {
          const match = cat === "all" || (item.dataset.cat || "") === cat;
          item.classList.toggle("is-hidden", !match);
          if (!match && item.classList.contains("is-open")) closeItem(item);
        });

        if (window.gsap) {
          const shown = items.filter((i) => !i.classList.contains("is-hidden"));
          window.gsap.fromTo(shown,
            { opacity: 0, y: 16 },
            { opacity: 1, y: 0, duration: 0.55, stagger: 0.05, ease: "power3.out", clearProps: "transform" }
          );
        }
        if (window.ScrollTrigger) window.ScrollTrigger.refresh();
      });
    });
  }

  /* ------------------------------------------------------------------
     OPEN FIRST ITEM + DEEP LINK (#faq-3)
  ------------------------------------------------------------------ */
  function initialState() {
    const hash = location.hash;
    if (hash && hash.indexOf("#faq-") === 0) {
      const target = $(hash + "", list) || document.getElementById(hash.slice(1));
      if (target && target.classList.contains("faq-item")) {
        openItem(target);
        setTimeout(() => {
          if (window.TDP && window.TDP.scrollTo) window.TDP.scrollTo(target, -120);
        }, 400);
        return;
      }
    }
    const first = items.find((i) => i.dataset.open === "true");
    if (first) openItem(first);
  }

  if (document.readyState === "complete") initialState();
  else window.addEventListener("load", initialState);
})();
