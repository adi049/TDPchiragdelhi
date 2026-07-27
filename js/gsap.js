/* ==========================================================================
   THE DENTAL POINT  —  gsap.js
   All GSAP + ScrollTrigger choreography:
   hero timeline, split-text reveals, scroll fades, parallax,
   image zoom, mouse parallax, magnetic buttons, tilt cards.
   ========================================================================== */

(function () {
  "use strict";

  if (typeof window.gsap === "undefined") return;

  const gsap = window.gsap;
  const ScrollTrigger = window.ScrollTrigger;
  if (ScrollTrigger) gsap.registerPlugin(ScrollTrigger);

  const $  = (s, c) => (c || document).querySelector(s);
  const $$ = (s, c) => Array.prototype.slice.call((c || document).querySelectorAll(s));
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const isTouch = window.matchMedia("(hover: none)").matches;

  gsap.defaults({ ease: "power3.out", duration: 1 });

  /* ==================================================================
     1. SPLIT TEXT HELPERS (no paid plugin — manual DOM split)
  ================================================================== */
  function splitLines(el) {
    if (!el || el.dataset.split) return [];
    el.dataset.split = "1";
    const raw = el.innerHTML.trim();
    // Split on <br> if authored, else treat whole as one line
    const parts = raw.split(/<br\s*\/?>/i);
    el.innerHTML = parts
      .map((p) => '<span class="split-line"><span>' + p.trim() + "</span></span>")
      .join("");
    return $$(".split-line > span", el);
  }

  function splitChars(el) {
    if (!el || el.dataset.chars) return [];
    el.dataset.chars = "1";
    const text = el.textContent;
    el.innerHTML = text
      .split("")
      .map((ch) => (ch === " " ? " " : '<span class="char">' + ch + "</span>"))
      .join("");
    return $$(".char", el);
  }

  /* ==================================================================
     2. HERO INTRO TIMELINE
  ================================================================== */
  function heroIntro() {
    const hero = $("#hero");
    if (!hero) return;

    const title = $(".hero__title", hero);
    const lines = splitLines(title);

    const tl = gsap.timeline({ defaults: { ease: "expo.out" }, delay: 0.1 });

    tl.from(".hero__eyebrow", { y: 26, opacity: 0, duration: 1 }, 0)
      .to(lines, { y: 0, duration: 1.35, stagger: 0.11 }, 0.12)
      .from(".hero__sub", { y: 24, opacity: 0, duration: 1.1 }, 0.55)
      .from(".hero__actions .btn", { y: 22, opacity: 0, duration: 1, stagger: 0.1 }, 0.7)
      .from(".hero__cards .glass-card", {
        x: 46, opacity: 0, duration: 1.15, stagger: 0.13, ease: "power4.out"
      }, 0.62)
      .from(".hero__scroll", { opacity: 0, y: -14, duration: 0.9 }, 1.1)
      .from(".hero__strip", { opacity: 0, y: 22, duration: 1 }, 1.0);

    // Hero media slow zoom-out on entry
    if (!reduced) {
      gsap.fromTo(".hero__media",
        { scale: 1.14 },
        { scale: 1, duration: 2.6, ease: "power2.out" }
      );
    }
    return tl;
  }

  /* ==================================================================
     3. GENERIC SCROLL REVEALS  ([data-anim])
  ================================================================== */
  function scrollReveals() {
    if (!ScrollTrigger) return;

    const map = {
      "fade-up":    { y: 42, opacity: 0 },
      "fade":       { opacity: 0 },
      "fade-left":  { x: -46, opacity: 0 },
      "fade-right": { x: 46, opacity: 0 },
      "scale":      { scale: 0.93, opacity: 0 }
    };

    $$("[data-anim]").forEach((el) => {
      const type = el.dataset.anim;
      const delay = parseFloat(el.dataset.delay || 0);

      if (type === "clip") {
        gsap.to(el, {
          clipPath: "inset(0 0 0% 0)",
          duration: 1.25,
          delay,
          ease: "power4.out",
          scrollTrigger: { trigger: el, start: "top 86%", once: true }
        });
        return;
      }

      const from = map[type];
      if (!from) return;

      gsap.to(el, {
        x: 0, y: 0, scale: 1, opacity: 1,
        duration: 1.15,
        delay,
        ease: "power3.out",
        scrollTrigger: { trigger: el, start: "top 88%", once: true }
      });
    });

    // Staggered groups
    $$("[data-anim-group]").forEach((group) => {
      const kids = Array.prototype.slice.call(group.children);
      gsap.set(kids, { y: 46, opacity: 0 });
      gsap.to(kids, {
        y: 0, opacity: 1,
        duration: 1.05,
        stagger: 0.09,
        ease: "power3.out",
        scrollTrigger: { trigger: group, start: "top 84%", once: true }
      });
    });
  }

  /* ==================================================================
     4. HEADING LINE REVEALS
  ================================================================== */
  function headingReveals() {
    if (!ScrollTrigger) return;
    $$("[data-split]").forEach((el) => {
      const lines = splitLines(el);
      if (!lines.length) return;
      gsap.to(lines, {
        y: 0,
        duration: 1.25,
        stagger: 0.1,
        ease: "expo.out",
        scrollTrigger: { trigger: el, start: "top 88%", once: true }
      });
    });

    $$("[data-chars]").forEach((el) => {
      const chars = splitChars(el);
      if (!chars.length) return;
      gsap.from(chars, {
        opacity: 0,
        y: 22,
        rotateX: -55,
        duration: 0.85,
        stagger: 0.024,
        ease: "back.out(1.6)",
        scrollTrigger: { trigger: el, start: "top 86%", once: true }
      });
    });
  }

  /* ==================================================================
     5. IMAGE REVEAL + PARALLAX ZOOM
  ================================================================== */
  function imageReveals() {
    if (!ScrollTrigger) return;

    $$(".reveal-img").forEach((el) => {
      ScrollTrigger.create({
        trigger: el,
        start: "top 84%",
        once: true,
        onEnter: () => el.classList.add("is-revealed")
      });
    });

    if (reduced) return;

    // Subtle parallax on marked media
    $$("[data-parallax]").forEach((el) => {
      const strength = parseFloat(el.dataset.parallax || 12);
      gsap.fromTo(el,
        { yPercent: -strength / 2 },
        {
          yPercent: strength / 2,
          ease: "none",
          scrollTrigger: { trigger: el.parentElement || el, start: "top bottom", end: "bottom top", scrub: 1.1 }
        }
      );
    });

    // Scroll-linked zoom for framed images
    $$("[data-zoom-img] img").forEach((img) => {
      gsap.fromTo(img,
        { scale: 1.16 },
        {
          scale: 1,
          ease: "none",
          scrollTrigger: { trigger: img.closest("[data-zoom-img]"), start: "top bottom", end: "top 30%", scrub: 1.2 }
        }
      );
    });
  }

  /* ==================================================================
     6. HERO SCROLL PARALLAX (media drifts, content fades)
  ================================================================== */
  function heroScrollParallax() {
    if (!ScrollTrigger || reduced) return;
    const hero = $("#hero");
    if (!hero) return;

    gsap.to(".hero__media", {
      yPercent: 16,
      scale: 1.08,
      ease: "none",
      scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: 0.8 }
    });

    gsap.to(".hero__inner", {
      yPercent: 12,
      opacity: 0.15,
      ease: "none",
      scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: 0.8 }
    });
  }

  /* ==================================================================
     7. MOUSE PARALLAX (hero + floating elements)
  ================================================================== */
  function mouseParallax() {
    if (reduced || isTouch) return;

    const layers = $$("[data-mouse]");
    if (!layers.length) return;

    const setters = layers.map((el) => ({
      el,
      depth: parseFloat(el.dataset.mouse || 14),
      x: gsap.quickTo(el, "x", { duration: 0.9, ease: "power3.out" }),
      y: gsap.quickTo(el, "y", { duration: 0.9, ease: "power3.out" })
    }));

    window.addEventListener("mousemove", (e) => {
      const cx = (e.clientX / window.innerWidth - 0.5) * 2;
      const cy = (e.clientY / window.innerHeight - 0.5) * 2;
      setters.forEach((s) => {
        s.x(-cx * s.depth);
        s.y(-cy * s.depth);
      });
    }, { passive: true });
  }

  /* ==================================================================
     8. MAGNETIC BUTTONS
  ================================================================== */
  function magnetic() {
    if (reduced || isTouch) return;

    $$(".btn, .floaty__btn, .swiper-nav button, .lb-btn").forEach((btn) => {
      const xTo = gsap.quickTo(btn, "x", { duration: 0.55, ease: "power3.out" });
      const yTo = gsap.quickTo(btn, "y", { duration: 0.55, ease: "power3.out" });

      btn.addEventListener("mousemove", (e) => {
        const r = btn.getBoundingClientRect();
        const mx = e.clientX - (r.left + r.width / 2);
        const my = e.clientY - (r.top + r.height / 2);
        xTo(mx * 0.28);
        yTo(my * 0.34);
      });
      btn.addEventListener("mouseleave", () => { xTo(0); yTo(0); });
    });
  }

  /* ==================================================================
     9. 3D TILT CARDS
  ================================================================== */
  function tiltCards() {
    if (reduced || isTouch) return;

    $$(".tilt").forEach((card) => {
      const rx = gsap.quickTo(card, "rotationX", { duration: 0.6, ease: "power3.out" });
      const ry = gsap.quickTo(card, "rotationY", { duration: 0.6, ease: "power3.out" });

      card.addEventListener("mousemove", (e) => {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width - 0.5;
        const py = (e.clientY - r.top) / r.height - 0.5;
        rx(-py * 7);
        ry(px * 9);
      });
      card.addEventListener("mouseenter", () => {
        gsap.to(card, { transformPerspective: 900, duration: 0.4 });
      });
      card.addEventListener("mouseleave", () => { rx(0); ry(0); });
    });
  }

  /* ==================================================================
     10. SECTION HEADER PIN-LIGHT (gold line draw)
  ================================================================== */
  function goldLines() {
    if (!ScrollTrigger) return;
    $$(".divider-gold").forEach((line) => {
      gsap.fromTo(line,
        { scaleX: 0, transformOrigin: "left center" },
        {
          scaleX: 1,
          duration: 1.1,
          ease: "power3.out",
          scrollTrigger: { trigger: line, start: "top 92%", once: true }
        }
      );
    });
  }

  /* ==================================================================
     11. SERVICE / GALLERY CARD ENTRANCE
  ================================================================== */
  function cardEntrances() {
    if (!ScrollTrigger) return;

    const batchIn = (els, opts) => {
      if (!els.length) return;
      gsap.set(els, { y: 54, opacity: 0 });
      ScrollTrigger.batch(els, {
        start: "top 88%",
        once: true,
        onEnter: (batch) =>
          gsap.to(batch, {
            y: 0, opacity: 1,
            duration: 1.05,
            stagger: 0.085,
            ease: "power3.out",
            overwrite: true
          }),
        ...(opts || {})
      });
    };

    batchIn($$(".svc-card"));
    batchIn($$(".why-card"));
    batchIn($$(".masonry__item"));
    batchIn($$(".info-card"));
    batchIn($$(".step"));
    batchIn($$(".faq-item"));
  }

  /* ==================================================================
     12. FLOATING DECOR
  ================================================================== */
  function floatDecor() {
    if (reduced) return;
    $$("[data-float]").forEach((el, i) => {
      const amt = parseFloat(el.dataset.float || 14);
      gsap.to(el, {
        y: -amt,
        duration: 3 + i * 0.4,
        ease: "sine.inOut",
        repeat: -1,
        yoyo: true,
        delay: i * 0.25
      });
    });
  }

  /* ==================================================================
     13. FOOTER / CTA REVEAL
  ================================================================== */
  function footerReveal() {
    if (!ScrollTrigger) return;
    const footer = $(".footer");
    if (!footer) return;

    gsap.from(footer.querySelectorAll(".footer__col"), {
      y: 40,
      opacity: 0,
      duration: 1,
      stagger: 0.08,
      ease: "power3.out",
      scrollTrigger: { trigger: footer, start: "top 90%", once: true }
    });
  }

  /* ==================================================================
     BOOT — wait for loader so intro isn't wasted behind the curtain
  ================================================================== */
  function boot() {
    heroIntro();
    scrollReveals();
    headingReveals();
    imageReveals();
    heroScrollParallax();
    mouseParallax();
    magnetic();
    tiltCards();
    goldLines();
    cardEntrances();
    floatDecor();
    footerReveal();

    if (ScrollTrigger) {
      ScrollTrigger.refresh();
      window.addEventListener("load", () => ScrollTrigger.refresh());
      // Refresh after fonts settle
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(() => ScrollTrigger.refresh());
      }
    }
  }

  let booted = false;
  function safeBoot() {
    if (booted) return;
    booted = true;
    boot();
  }

  document.addEventListener("tdp:ready", safeBoot);
  // Fallback if loader never fires
  window.addEventListener("load", () => setTimeout(safeBoot, 3600));
})();
