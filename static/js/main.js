// Nav con fondo al hacer scroll + menú móvil
const nav = document.querySelector("[data-nav]");
const onScroll = () => nav.classList.toggle("is-scrolled", window.scrollY > 40);
onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

document.querySelector("[data-toggle]")?.addEventListener("click", () => {
  nav.classList.toggle("is-open");
  document.body.style.overflow = nav.classList.contains("is-open") ? "hidden" : "";
});

// Animaciones de aparición
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
  });
}, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

document.querySelectorAll(".reveal").forEach((el, i) => {
  el.style.transitionDelay = `${(i % 5) * 80}ms`;
  io.observe(el);
});
