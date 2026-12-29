/* ============================================================
   O's Streetfood – små förbättringar ovanpå de färdiga sidorna.
   Allt innehåll finns redan i HTML:en, så sidorna fungerar och
   går att läsa även utan det här skriptet.
   ============================================================ */
(function () {
  "use strict";

  const lugnt = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- årtal i sidfoten ---------- */

  document.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- rullande text ----------
     Samma fart på alla sidor: tiden räknas ut från textens bredd. */

  const FART = 45; /* px per sekund */
  const track = document.querySelector(".marquee-track");
  if (track) {
    const satt = () => {
      const w = track.firstElementChild.getBoundingClientRect().width;
      if (w > 0) track.style.animationDuration = (w / FART).toFixed(2) + "s";
    };
    satt();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(satt);
  }

  /* ---------- mjuk intoning vid scroll ----------
     Bara det som ligger nedanför skärmen göms, och först när vi vet
     att det går att visa igen. */

  if (!lugnt && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (poster) => {
        poster.forEach((p) => {
          if (!p.isIntersecting) return;
          p.target.classList.add("is-visible");
          io.unobserve(p.target);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }
    );
    document.querySelectorAll("[data-reveal]").forEach((el) => {
      if (el.getBoundingClientRect().top < innerHeight) return;
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  /* ---------- bildspel ---------- */

  const root = document.querySelector("[data-slideshow]");
  if (root) {
    const slides = root.querySelectorAll(".slide");
    const dots = root.querySelectorAll(".slide-dot");
    let idx = 0;
    let timer = null;

    const visa = (n) => {
      slides[idx].classList.remove("is-active");
      dots[idx].classList.remove("is-active");
      idx = (n + slides.length) % slides.length;
      slides[idx].classList.add("is-active");
      dots[idx].classList.add("is-active");
    };
    const stopp = () => { clearInterval(timer); timer = null; };
    const start = () => {
      stopp();
      if (!lugnt) timer = setInterval(() => visa(idx + 1), 5000);
    };
    /* Byter man bild själv börjar de fem sekunderna om. */
    const sjalv = (n) => { visa(n); start(); };

    dots.forEach((d) => d.addEventListener("click", () => sjalv(Number(d.dataset.slide))));
    root.querySelectorAll(".slide-edge").forEach((e) =>
      e.addEventListener("click", () => sjalv(idx + Number(e.dataset.dir)))
    );

    /* Svep med fingret */
    let x0 = 0, y0 = 0;
    root.addEventListener("touchstart", (e) => {
      x0 = e.touches[0].clientX;
      y0 = e.touches[0].clientY;
    }, { passive: true });
    root.addEventListener("touchend", (e) => {
      const dx = e.changedTouches[0].clientX - x0;
      const dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) sjalv(idx + (dx < 0 ? 1 : -1));
    }, { passive: true });

    /* Pausa medan musen vilar på bilden */
    root.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") stopp(); });
    root.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") start(); });
    start();
  }
})();
