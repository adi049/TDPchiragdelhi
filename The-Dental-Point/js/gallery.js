/* ==========================================================================
   THE DENTAL POINT  —  gallery.js
   Masonry filtering + premium lightbox (keyboard, swipe, preload).
   ========================================================================== */

(function () {
  "use strict";

  const $  = (s, c) => (c || document).querySelector(s);
  const $$ = (s, c) => Array.prototype.slice.call((c || document).querySelectorAll(s));

  const grid = $("#masonry");
  if (!grid) return;

  const items = $$(".masonry__item", grid);
  const lightbox = $("#lightbox");
  const lbImg = $("#lbImg");
  const lbTitle = $("#lbTitle");
  const lbSub = $("#lbSub");
  const lbCount = $("#lbCount");

  let visible = items.slice();
  let index = 0;

  /* ------------------------------------------------------------------
     FILTERING
  ------------------------------------------------------------------ */
  function applyFilter(cat) {
    visible = [];
    items.forEach((item) => {
      const match = cat === "all" || (item.dataset.cat || "").split(" ").indexOf(cat) !== -1;
      if (match) {
        item.classList.remove("is-hidden");
        visible.push(item);
        if (window.gsap) {
          window.gsap.fromTo(item,
            { opacity: 0, y: 22, scale: 0.97 },
            { opacity: 1, y: 0, scale: 1, duration: 0.7, ease: "power3.out", clearProps: "transform" }
          );
        }
      } else {
        item.classList.add("is-hidden");
      }
    });
    if (window.ScrollTrigger) window.ScrollTrigger.refresh();
  }

  $$(".gal-filter button").forEach((btn) => {
    btn.addEventListener("click", () => {
      $$(".gal-filter button").forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      applyFilter(btn.dataset.filter || "all");
    });
  });

  /* ------------------------------------------------------------------
     LIGHTBOX
  ------------------------------------------------------------------ */
  function preload(i) {
    const item = visible[i];
    if (!item) return;
    const src = item.dataset.full || $("img", item).getAttribute("src");
    const im = new Image();
    im.src = src;
  }

  function render(i) {
    const item = visible[i];
    if (!item || !lbImg) return;
    const img = $("img", item);
    const src = item.dataset.full || img.getAttribute("src");

    if (window.gsap) {
      window.gsap.to(lbImg, {
        opacity: 0, scale: 0.98, duration: 0.2, ease: "power2.in",
        onComplete: () => {
          lbImg.src = src;
          lbImg.alt = img.alt || "";
          window.gsap.to(lbImg, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" });
        }
      });
    } else {
      lbImg.src = src;
      lbImg.alt = img.alt || "";
    }

    if (lbTitle) lbTitle.textContent = item.dataset.title || "The Dental Point";
    if (lbSub) lbSub.textContent = item.dataset.sub || "Clinic";
    if (lbCount) lbCount.textContent = (i + 1) + " / " + visible.length;

    preload((i + 1) % visible.length);
    preload((i - 1 + visible.length) % visible.length);
  }

  function open(i) {
    if (!lightbox) return;
    index = i;
    render(index);
    lightbox.classList.add("is-open");
    lightbox.setAttribute("aria-hidden", "false");
    if (window.TDP && window.TDP.stopScroll) window.TDP.stopScroll();
    const close = $(".lb-close", lightbox);
    if (close) close.focus();
  }

  function close() {
    if (!lightbox) return;
    lightbox.classList.remove("is-open");
    lightbox.setAttribute("aria-hidden", "true");
    if (window.TDP && window.TDP.startScroll) window.TDP.startScroll();
  }

  function next() { index = (index + 1) % visible.length; render(index); }
  function prev() { index = (index - 1 + visible.length) % visible.length; render(index); }

  items.forEach((item) => {
    item.setAttribute("tabindex", "0");
    item.setAttribute("role", "button");
    const openFromItem = () => {
      const i = visible.indexOf(item);
      open(i === -1 ? 0 : i);
    };
    item.addEventListener("click", openFromItem);
    item.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openFromItem(); }
    });
  });

  if (lightbox) {
    const closeBtn = $(".lb-close", lightbox);
    const nextBtn = $(".lb-next", lightbox);
    const prevBtn = $(".lb-prev", lightbox);

    if (closeBtn) closeBtn.addEventListener("click", close);
    if (nextBtn) nextBtn.addEventListener("click", next);
    if (prevBtn) prevBtn.addEventListener("click", prev);

    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) close();
    });

    document.addEventListener("keydown", (e) => {
      if (!lightbox.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") next();
      if (e.key === "ArrowLeft") prev();
    });

    // swipe
    let sx = 0, sy = 0;
    lightbox.addEventListener("touchstart", (e) => {
      sx = e.changedTouches[0].clientX;
      sy = e.changedTouches[0].clientY;
    }, { passive: true });

    lightbox.addEventListener("touchend", (e) => {
      const dx = e.changedTouches[0].clientX - sx;
      const dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy)) {
        dx < 0 ? next() : prev();
      } else if (dy > 90 && Math.abs(dy) > Math.abs(dx)) {
        close();
      }
    }, { passive: true });
  }
})();
