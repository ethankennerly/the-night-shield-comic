// Shows one page at a time. The address says which one (#page-4), so links and
// the browser's Back button work. Without this script, all pages show in order.
const pages = [...document.querySelectorAll(".page")];
const texts = [...document.querySelectorAll("details")];
const links = [...document.querySelectorAll("footer li a")];
const byId = (id) => document.getElementById(id);
const previous = byId("previous"), next = byId("next"), enlarge = byId("enlarge");
let current = -1;

function wanted() {
  const i = pages.findIndex((page) => "#" + page.id === location.hash);
  return Math.max(i, 0);
}

function preload(i) {
  const img = pages[i]?.querySelector("img");
  if (img) new Image().src = img.src;
}

function show(i) {
  if (i === current) return;
  const old = pages[current], page = pages[i], first = !old;
  const focusWasInside = old?.contains(document.activeElement);
  old?.classList.remove("on");
  page.classList.add("on");
  current = i;

  const title = page.dataset.title, place = `${i + 1} of ${pages.length}`;
  document.title = `${title}, page ${place} | The Night Shield`;
  byId("position").querySelector("strong").textContent = title;
  byId("position").querySelector("span").textContent = place;
  // aria-disabled, not disabled, so that a keyboard user doesn't lose their place.
  previous.setAttribute("aria-disabled", i === 0);
  next.setAttribute("aria-disabled", i === pages.length - 1);
  links.forEach((link, k) => k === i ? link.setAttribute("aria-current", "page") : link.removeAttribute("aria-current"));

  if (!first) byId("announce").textContent = `Page ${place}: ${title}`;
  if (focusWasInside) page.querySelector("h2").focus({ preventScroll: true });
  scrollTo(0, 0);
  const img = page.querySelector("img");
  if (img) img.loading = "eager";
  const neighbors = () => { preload(i + 1); preload(i - 1); };
  if (img && !img.complete) img.addEventListener("load", neighbors, { once: true });
  else neighbors();
}

function go(i) {
  if (i < 0 || i >= pages.length || i === current) return;
  // Not location.hash = ..., which would take the keyboard focus off the button.
  history.pushState(null, "", "#" + pages[i].id);
  show(i);
}

previous.addEventListener("click", () => go(current - 1));
next.addEventListener("click", () => go(current + 1));
addEventListener("popstate", () => show(wanted())); // Back, Forward, and links to a page

addEventListener("keydown", (e) => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
  const to = { ArrowLeft: current - 1, ArrowRight: current + 1, Home: 0, End: pages.length - 1 }[e.key];
  if (to === undefined) return;
  e.preventDefault();
  go(to);
});

// Swipe with one finger, but not while the reader is pinched in to look closely.
let start = null;
addEventListener("touchstart", (e) => {
  const zoomed = window.visualViewport && visualViewport.scale > 1.05;
  start = e.touches.length === 1 && !zoomed ? e.touches[0] : null;
}, { passive: true });
addEventListener("touchend", (e) => {
  if (!start) return;
  const dx = e.changedTouches[0].clientX - start.clientX, dy = e.changedTouches[0].clientY - start.clientY;
  start = null;
  if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) go(current + (dx < 0 ? 1 : -1));
}, { passive: true });

enlarge.addEventListener("click", () => {
  const large = document.documentElement.classList.toggle("large");
  enlarge.setAttribute("aria-pressed", large);
});

// Open the text once, and it stays open on every page.
texts.forEach((text) => text.addEventListener("toggle", () => {
  texts.forEach((other) => { if (other.open !== text.open) other.open = text.open; });
}));

show(wanted());
