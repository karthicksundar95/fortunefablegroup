document.documentElement.classList.add("js");

const menuButton = document.querySelector(".menu-button");
const nav = document.querySelector(".site-nav");

menuButton?.addEventListener("click", () => {
  const isOpen = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!isOpen));
  nav?.classList.toggle("is-open", !isOpen);
});

nav?.addEventListener("click", (event) => {
  if (event.target instanceof HTMLAnchorElement) {
    menuButton?.setAttribute("aria-expanded", "false");
    nav.classList.remove("is-open");
  }
});

function closeMenu(returnFocus) {
  if (menuButton?.getAttribute("aria-expanded") !== "true") return;
  menuButton.setAttribute("aria-expanded", "false");
  nav?.classList.remove("is-open");
  if (returnFocus) menuButton.focus();
}

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeMenu(true);
});

document.addEventListener("click", (event) => {
  if (event.target instanceof Node && !document.querySelector(".site-header")?.contains(event.target)) closeMenu(false);
});

const header = document.querySelector(".site-header");
const prologue = document.querySelector("[data-prologue]");
let lastScroll = window.scrollY;

function updateHeader() {
  const y = window.scrollY;
  const pastHero = y > (prologue ? prologue.offsetHeight : window.innerHeight) - 80 || header?.hasAttribute("data-inner");
  const menuOpen = menuButton?.getAttribute("aria-expanded") === "true";
  header?.classList.toggle("is-solid", pastHero || menuOpen);
  if (Math.abs(y - lastScroll) > 6 || !pastHero) {
    header?.classList.toggle("is-away", pastHero && y > lastScroll && !menuOpen);
    lastScroll = y;
  }
}

window.addEventListener("scroll", updateHeader, { passive: true });
menuButton?.addEventListener("click", updateHeader);
updateHeader();

const revealSections = document.querySelectorAll(".reveal");

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08 },
  );

  revealSections.forEach((section) => observer.observe(section));
} else {
  revealSections.forEach((section) => section.classList.add("is-visible"));
}

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const clamp = (value) => Math.min(1, Math.max(0, value));

// Each chapter opens from a seam of light, then gains its colour while it is read.
const chapters = [...document.querySelectorAll("[data-chapter]")];
const verse = document.querySelector("#foundation");
let storyFrame = 0;

function updateStory() {
  storyFrame = 0;
  const height = window.innerHeight;
  chapters.forEach((chapter) => {
    const box = chapter.getBoundingClientRect();
    if (box.top > height * 1.2 || box.bottom < -height * 0.2) return;
    const open = clamp((height * 0.62 - box.top) / (height * 0.86));
    const tone = clamp((height * 0.02 - box.top) / (height * 0.5));
    chapter.style.setProperty("--open", (1 - (1 - open) ** 2.4).toFixed(4));
    chapter.style.setProperty("--tone", tone.toFixed(3));
  });
  if (verse) {
    const box = verse.getBoundingClientRect();
    verse.style.setProperty("--verse", clamp((height * 0.35 - box.top) / (height * 0.95)).toFixed(3));
  }
}

function queueStory() {
  if (!storyFrame && !reducedMotion.matches) storyFrame = requestAnimationFrame(updateStory);
}

window.addEventListener("scroll", queueStory, { passive: true });
window.addEventListener("resize", queueStory);
queueStory();

const film = document.querySelector(".chapter video");
if (film && !reducedMotion.matches) {
  new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) film.play().catch(() => {});
    else film.pause();
  }).observe(film.closest(".chapter"));
}
