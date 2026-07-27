/* ==========================================================================
   THE DENTAL POINT  —  script.js
   Core: loader, Lenis smooth scroll, navbar, drawer, counters, forms,
         floating actions, lazy images, page transitions, utilities.
   Vanilla JS only.
   ========================================================================== */

(function () {
  "use strict";

  /* ------------------------------------------------------------------
     GLOBAL NAMESPACE
  ------------------------------------------------------------------ */
  const TDP = (window.TDP = window.TDP || {});

  TDP.config = {
    phone: "8076690131",
    whatsapp: "918076690131",
    clinicPhone: "9818077886"
  };

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  TDP.prefersReduced = prefersReduced;

  const $  = (sel, ctx) => (ctx || document).querySelector(sel);
  const $$ = (sel, ctx) => Array.prototype.slice.call((ctx || document).querySelectorAll(sel));
  TDP.$ = $; TDP.$$ = $$;

  /* Mark JS availability early so CSS initial states apply */
  document.documentElement.classList.add("js-ready");

  /* ==================================================================
     1. LENIS SMOOTH SCROLL
  ================================================================== */
  function initLenis() {
    if (prefersReduced || typeof window.Lenis === "undefined") {
      TDP.lenis = null;
      return;
    }
    const lenis = new window.Lenis({
      duration: 1.15,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      orientation: "vertical",
      smoothWheel: true,
      wheelMultiplier: 1,
      touchMultiplier: 1.6,
      lerp: 0.1
    });
    TDP.lenis = lenis;

    // If GSAP ScrollTrigger exists, drive Lenis from GSAP ticker (best sync)
    if (window.gsap && window.ScrollTrigger) {
      lenis.on("scroll", window.ScrollTrigger.update);
      window.gsap.ticker.add((time) => lenis.raf(time * 1000));
      window.gsap.ticker.lagSmoothing(0);
    } else {
      const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  }

  TDP.scrollTo = function (target, offset) {
    const off = typeof offset === "number" ? offset : -70;
    if (TDP.lenis) {
      TDP.lenis.scrollTo(target, { offset: off, duration: 1.3 });
    } else {
      const el = typeof target === "string" ? $(target) : target;
      if (!el) return;
      const y = el.getBoundingClientRect().top + window.pageYOffset + off;
      window.scrollTo({ top: y, behavior: prefersReduced ? "auto" : "smooth" });
    }
  };

  TDP.stopScroll = function () { if (TDP.lenis) TDP.lenis.stop(); document.body.classList.add("is-locked"); };
  TDP.startScroll = function () { if (TDP.lenis) TDP.lenis.start(); document.body.classList.remove("is-locked"); };

  /* ==================================================================
     2. LOADER
  ================================================================== */
  function initLoader() {
    const loader = $("#loader");
    if (!loader) { document.body.classList.add("is-loaded"); fireReady(); return; }

    const bar = $(".loader__bar span", loader);
    let progress = 0;
    let done = false;

    // Lock scroll while loading
    document.body.classList.add("is-locked");

    const tick = setInterval(() => {
      progress += Math.random() * 13 + 5;
      if (progress > 92) progress = 92;
      if (bar) bar.style.width = progress + "%";
    }, 130);

    function finish() {
      if (done) return;
      done = true;
      clearInterval(tick);
      if (bar) bar.style.width = "100%";

      setTimeout(() => {
        loader.classList.add("is-done");
        document.body.classList.remove("is-locked");
        document.body.classList.add("is-loaded");
        setTimeout(() => { loader.style.display = "none"; }, 850);
        fireReady();
      }, 380);
    }

    // Wait for window load, but never hang longer than 3.2s
    if (document.readyState === "complete") setTimeout(finish, 620);
    else window.addEventListener("load", () => setTimeout(finish, 480));
    setTimeout(finish, 3200);
  }

  function fireReady() {
    document.dispatchEvent(new CustomEvent("tdp:ready"));
    const nav = $("#nav");
    if (nav) setTimeout(() => nav.classList.add("is-entered"), 120);
  }

  /* ==================================================================
     3. NAVBAR + MOBILE DRAWER
  ================================================================== */
  function initNav() {
    const nav = $("#nav");
    if (!nav) return;

    const burger = $("#burger");
    const drawer = $("#drawer");
    const progress = $("#scrollProgress");
    const toTop = $("#toTop");
    const isInner = document.body.classList.contains("page-inner");

    if (isInner) nav.classList.add("is-solid");

    let ticking = false;
    function onScroll() {
      const y = window.pageYOffset || document.documentElement.scrollTop;

      if (y > 60) nav.classList.add("is-scrolled");
      else nav.classList.remove("is-scrolled");

      if (progress) {
        const h = document.documentElement.scrollHeight - window.innerHeight;
        progress.style.width = (h > 0 ? (y / h) * 100 : 0) + "%";
      }
      if (toTop) toTop.classList.toggle("is-visible", y > 620);
      ticking = false;
    }
    function requestScroll() {
      if (!ticking) { window.requestAnimationFrame(onScroll); ticking = true; }
    }
    window.addEventListener("scroll", requestScroll, { passive: true });
    onScroll();

    /* --- drawer --- */
    function closeDrawer() {
      if (!drawer) return;
      drawer.classList.remove("is-open");
      if (burger) { burger.classList.remove("is-open"); burger.setAttribute("aria-expanded", "false"); }
      TDP.startScroll();
    }
    function openDrawer() {
      if (!drawer) return;
      drawer.classList.add("is-open");
      if (burger) { burger.classList.add("is-open"); burger.setAttribute("aria-expanded", "true"); }
      TDP.stopScroll();
    }
    if (burger && drawer) {
      burger.addEventListener("click", () => {
        drawer.classList.contains("is-open") ? closeDrawer() : openDrawer();
      });
      $$(".nav-drawer__link, .nav-drawer .btn", drawer).forEach((a) => {
        a.addEventListener("click", () => setTimeout(closeDrawer, 60));
      });
    }
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeDrawer();
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 1024) closeDrawer();
    });

    /* --- to top --- */
    if (toTop) {
      toTop.addEventListener("click", () => {
        if (TDP.lenis) TDP.lenis.scrollTo(0, { duration: 1.4 });
        else window.scrollTo({ top: 0, behavior: prefersReduced ? "auto" : "smooth" });
      });
    }

    /* --- active link highlighting for current page --- */
    const path = (location.pathname.split("/").pop() || "index.html").toLowerCase();
    $$(".nav__link, .nav-drawer__link").forEach((a) => {
      const href = (a.getAttribute("href") || "").split("#")[0].toLowerCase();
      if (href && href === path) a.classList.add("is-active");
    });
  }

  /* ==================================================================
     4. ANCHOR SMOOTH SCROLL
  ================================================================== */
  function initAnchors() {
    document.addEventListener("click", (e) => {
      const a = e.target.closest('a[href*="#"]');
      if (!a) return;
      const href = a.getAttribute("href");
      if (!href || href === "#") return;

      const [file, hash] = href.split("#");
      if (!hash) return;

      const current = location.pathname.split("/").pop() || "index.html";
      const targetsThisPage = !file || file === "" || file === current;
      if (!targetsThisPage) return; // let browser navigate

      const el = document.getElementById(hash);
      if (!el) return;
      e.preventDefault();
      TDP.scrollTo(el, -80);
      history.replaceState(null, "", "#" + hash);
    });

    // Handle deep-link on load (after loader)
    document.addEventListener("tdp:ready", () => {
      if (location.hash.length > 1) {
        const el = document.getElementById(location.hash.slice(1));
        if (el) setTimeout(() => TDP.scrollTo(el, -80), 260);
      }
    });
  }

  /* ==================================================================
     5. COUNTERS
  ================================================================== */
  function animateCounter(el) {
    const target = parseFloat(el.dataset.count || "0");
    const decimals = parseInt(el.dataset.decimals || "0", 10);
    const dur = parseInt(el.dataset.duration || "1900", 10);
    const card = el.closest(".counter");
    if (card) card.classList.add("is-counting");

    if (prefersReduced) { el.textContent = target.toFixed(decimals); return; }

    const start = performance.now();
    function frame(now) {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 4);
      const val = target * eased;
      el.textContent = decimals ? val.toFixed(decimals) : Math.floor(val).toLocaleString("en-IN");
      if (p < 1) requestAnimationFrame(frame);
      else {
        el.textContent = decimals ? target.toFixed(decimals) : Math.floor(target).toLocaleString("en-IN");
        if (card) card.classList.remove("is-counting");
      }
    }
    requestAnimationFrame(frame);
  }

  function initCounters() {
    const nums = $$("[data-count]");
    if (!nums.length) return;
    if (!("IntersectionObserver" in window)) { nums.forEach(animateCounter); return; }

    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting && !entry.target.dataset.done) {
          entry.target.dataset.done = "1";
          animateCounter(entry.target);
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.45, rootMargin: "0px 0px -8% 0px" });

    nums.forEach((n) => io.observe(n));
  }

  /* ==================================================================
     6. BEFORE / AFTER SLIDER
  ================================================================== */
  function initBeforeAfter() {
    $$(".ba").forEach((ba) => {
      const wrap = $(".ba__before-wrap", ba);
      const handle = $(".ba__handle", ba);
      if (!wrap || !handle) return;

      const beforeImg = $("img", wrap);
      let dragging = false;
      let pos = 50;

      function sizeInner() {
        if (beforeImg) beforeImg.style.width = ba.clientWidth + "px";
      }
      function set(p, instant) {
        pos = Math.max(0, Math.min(100, p));
        wrap.style.width = pos + "%";
        handle.style.left = pos + "%";
        if (instant) { wrap.style.transition = "none"; handle.style.transition = "none"; }
      }
      function fromEvent(e) {
        const rect = ba.getBoundingClientRect();
        const x = (e.touches ? e.touches[0].clientX : e.clientX) - rect.left;
        set((x / rect.width) * 100, true);
      }

      sizeInner();
      set(50, true);
      window.addEventListener("resize", sizeInner);

      // Pointer / mouse
      ba.addEventListener("pointerdown", (e) => {
        dragging = true;
        ba.setPointerCapture && ba.setPointerCapture(e.pointerId);
        fromEvent(e);
      });
      ba.addEventListener("pointermove", (e) => {
        if (!dragging) return;
        e.preventDefault();
        fromEvent(e);
      });
      ["pointerup", "pointercancel", "pointerleave"].forEach((ev) =>
        ba.addEventListener(ev, () => { dragging = false; })
      );

      // Touch fallback
      ba.addEventListener("touchstart", (e) => { dragging = true; fromEvent(e); }, { passive: true });
      ba.addEventListener("touchmove", (e) => { if (dragging) fromEvent(e); }, { passive: true });
      ba.addEventListener("touchend", () => { dragging = false; });

      // Hover-follow subtle (desktop, when not dragging)
      ba.addEventListener("mousemove", (e) => {
        if (dragging || window.matchMedia("(hover: none)").matches) return;
        const rect = ba.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const p = (x / rect.width) * 100;
        set(pos + (p - pos) * 0.14, true);
      });

      // Keyboard a11y
      handle.setAttribute("tabindex", "0");
      handle.setAttribute("role", "slider");
      handle.setAttribute("aria-label", "Compare before and after");
      handle.addEventListener("keydown", (e) => {
        if (e.key === "ArrowLeft") { set(pos - 3); e.preventDefault(); }
        if (e.key === "ArrowRight") { set(pos + 3); e.preventDefault(); }
      });

      // Intro sweep once visible
      if (!prefersReduced && "IntersectionObserver" in window) {
        const io = new IntersectionObserver((ents) => {
          ents.forEach((en) => {
            if (!en.isIntersecting) return;
            io.disconnect();
            let t = 0;
            const startPos = 50;
            const anim = setInterval(() => {
              t += 0.045;
              if (t >= 1) { clearInterval(anim); set(50, true); return; }
              const wave = Math.sin(t * Math.PI * 2) * 24;
              set(startPos + wave, true);
            }, 16);
          });
        }, { threshold: 0.4 });
        io.observe(ba);
      }
    });
  }

  /* ==================================================================
     7. TESTIMONIALS SWIPER
  ================================================================== */
  function initSwiper() {
    if (typeof window.Swiper === "undefined") return;
    const el = $(".testi-swiper");
    if (!el) return;

    TDP.testiSwiper = new window.Swiper(el, {
      slidesPerView: 1,
      spaceBetween: 24,
      grabCursor: true,
      speed: 780,
      loop: true,
      autoplay: prefersReduced ? false : { delay: 4200, disableOnInteraction: false, pauseOnMouseEnter: true },
      pagination: { el: ".testi-swiper .swiper-pagination", clickable: true },
      navigation: { nextEl: "#testiNext", prevEl: "#testiPrev" },
      breakpoints: {
        640:  { slidesPerView: 1.35, spaceBetween: 22 },
        900:  { slidesPerView: 2, spaceBetween: 26 },
        1200: { slidesPerView: 3, spaceBetween: 30 }
      },
      a11y: { enabled: true }
    });
  }

  /* ==================================================================
     8. CONTACT / APPOINTMENT FORM
  ================================================================== */
  function initForms() {
    $$("form[data-tdp-form]").forEach((form) => {
      const success = $(".form-success", form);

      function setError(field, msg) {
        const wrap = field.closest(".field");
        if (!wrap) return;
        wrap.classList.add("has-error");
        const err = $(".field__err", wrap);
        if (err && msg) err.textContent = msg;
      }
      function clearError(field) {
        const wrap = field.closest(".field");
        if (wrap) wrap.classList.remove("has-error");
      }

      $$("input, textarea, select", form).forEach((f) => {
        f.addEventListener("input", () => clearError(f));
        f.addEventListener("blur", () => { if (f.value.trim()) clearError(f); });
      });

      form.addEventListener("submit", (e) => {
        e.preventDefault();
        let valid = true;

        const name = $('[name="name"]', form);
        const phone = $('[name="phone"]', form);
        const message = $('[name="message"]', form);
        const service = $('[name="service"]', form);

        if (name && name.value.trim().length < 2) { setError(name, "Please enter your full name."); valid = false; }
        if (phone) {
          const digits = phone.value.replace(/\D/g, "");
          if (digits.length < 10) { setError(phone, "Please enter a valid 10-digit mobile number."); valid = false; }
        }
        if (message && message.hasAttribute("required") && message.value.trim().length < 5) {
          setError(message, "Please tell us briefly how we can help."); valid = false;
        }

        if (!valid) {
          const firstErr = $(".field.has-error", form);
          if (firstErr) TDP.scrollTo(firstErr, -140);
          return;
        }

        const btn = $('button[type="submit"]', form);
        const original = btn ? btn.innerHTML : "";
        if (btn) { btn.disabled = true; btn.innerHTML = "Sending…"; }

        // No backend: compose a WhatsApp message so the enquiry actually reaches the clinic.
        setTimeout(() => {
          if (success) {
            success.classList.add("is-visible");
            TDP.scrollTo(success, -160);
          }
          if (btn) { btn.disabled = false; btn.innerHTML = original; }

          const txt =
            "New Appointment Request%0A" +
            "-------------------------%0A" +
            "Name: " + encodeURIComponent(name ? name.value.trim() : "") + "%0A" +
            "Phone: " + encodeURIComponent(phone ? phone.value.trim() : "") + "%0A" +
            (service && service.value ? "Service: " + encodeURIComponent(service.value) + "%0A" : "") +
            "Message: " + encodeURIComponent(message ? message.value.trim() : "");

          const waUrl = "https://wa.me/" + TDP.config.whatsapp + "?text=" + txt;
          const w = window.open(waUrl, "_blank");
          if (!w) { /* popup blocked — success message still shown */ }

          form.reset();
          setTimeout(() => { if (success) success.classList.remove("is-visible"); }, 9000);
        }, 900);
      });
    });
  }

  /* ==================================================================
     9. WORKING HOURS — highlight today
  ================================================================== */
  function initHours() {
    const rows = $$("[data-day]");
    if (!rows.length) return;
    const today = new Date().getDay(); // 0 Sun … 6 Sat
    rows.forEach((row) => {
      const days = (row.dataset.day || "").split(",").map(Number);
      if (days.indexOf(today) !== -1) row.classList.add("is-today");
    });
  }

  /* ==================================================================
     10. LAZY IMAGE FADE-IN
  ================================================================== */
  function initLazyImages() {
    $$("img").forEach((img) => {
      if (img.complete && img.naturalWidth > 0) img.classList.add("is-loaded");
      else img.addEventListener("load", () => img.classList.add("is-loaded"), { once: true });
      img.addEventListener("error", () => img.classList.add("is-loaded"), { once: true });
    });
  }

  /* ==================================================================
     11. HERO VIDEO SAFETY (autoplay fallbacks)
  ================================================================== */
  function initHeroVideo() {
    const video = $("#heroVideo");
    if (!video) return;

    video.muted = true;
    video.playsInline = true;

    const tryPlay = () => {
      const p = video.play();
      if (p && typeof p.catch === "function") {
        p.catch(() => {
          // Autoplay blocked → poster remains, which still looks good.
          video.style.display = "none";
          const fb = $(".hero__fallback");
          if (fb) fb.style.opacity = "1";
        });
      }
    };
    if (video.readyState >= 2) tryPlay();
    else video.addEventListener("loadeddata", tryPlay, { once: true });

    // Pause when tab hidden / hero scrolled away → saves battery
    document.addEventListener("visibilitychange", () => {
      if (document.hidden) video.pause(); else tryPlay();
    });

    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((ents) => {
        ents.forEach((en) => { en.isIntersecting ? tryPlay() : video.pause(); });
      }, { threshold: 0.05 });
      io.observe(video);
    }
  }

  /* ==================================================================
     12. PAGE TRANSITIONS (curtain)
  ================================================================== */
  function initPageTransition() {
    const curtain = $("#curtain");
    if (!curtain) return;

    // entrance
    document.addEventListener("tdp:ready", () => {
      curtain.classList.remove("is-out");
      curtain.classList.add("is-in");
      setTimeout(() => curtain.classList.remove("is-in"), 950);
    });

    if (prefersReduced) return;

    document.addEventListener("click", (e) => {
      const a = e.target.closest("a");
      if (!a) return;
      const href = a.getAttribute("href");
      if (!href) return;
      if (a.target === "_blank" || a.hasAttribute("download")) return;
      if (href.startsWith("#") || href.startsWith("tel:") || href.startsWith("mailto:") ||
          href.startsWith("http") || href.startsWith("//")) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;

      const current = location.pathname.split("/").pop() || "index.html";
      const targetFile = href.split("#")[0];
      if (targetFile === current || targetFile === "") return;

      e.preventDefault();
      curtain.classList.add("is-out");
      setTimeout(() => { window.location.href = href; }, 620);
    });

    // Handle back/forward cache
    window.addEventListener("pageshow", (e) => {
      if (e.persisted) {
        curtain.classList.remove("is-out");
        curtain.classList.add("is-in");
        setTimeout(() => curtain.classList.remove("is-in"), 900);
      }
    });
  }

  /* ==================================================================
     13. YEAR + SMALL DYNAMICS
  ================================================================== */
  function initMisc() {
    $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });

    // Duplicate marquee content for seamless loop
    $$(".marquee__track").forEach((track) => {
      if (track.dataset.cloned) return;
      track.dataset.cloned = "1";
      track.innerHTML += track.innerHTML;
    });
  }

  /* ==================================================================
     BOOT
  ================================================================== */
  function boot() {
    initLoader();
    initLenis();
    initNav();
    initAnchors();
    initCounters();
    initBeforeAfter();
    initSwiper();
    initForms();
    initHours();
    initLazyImages();
    initHeroVideo();
    initPageTransition();
    initMisc();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
