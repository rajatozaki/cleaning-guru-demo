const menuButton = document.querySelector(".mobile-menu");
const navigation = document.querySelector("#site-nav");

function setMenu(open) {
  navigation.toggleAttribute("data-open", open);
  menuButton.setAttribute("aria-expanded", String(open));
  menuButton.setAttribute("aria-label", open ? "Close menu" : "Open menu");
}

menuButton.addEventListener("click", () => {
  setMenu(menuButton.getAttribute("aria-expanded") === "false");
});

navigation.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenu(false);
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && navigation.hasAttribute("data-open")) {
    setMenu(false);
    menuButton.focus();
  }
});

const quoteDialog = document.querySelector("#quote-dialog");
const quoteForm = document.querySelector("#quote-form");

document.querySelectorAll("[data-quote]").forEach((trigger) => {
  trigger.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const service = trigger.dataset.service;
    if (service) quoteForm.elements.service.value = service;
    quoteDialog.showModal();
  });
});

quoteForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const form = new FormData(quoteForm);
  const subject = "Cleaning Guru quote request";
  const lines = [
    "Hi Cleaning Guru,",
    "",
    "I’d like a quote for the following service.",
    "",
    "Name: " + form.get("name"),
    "Email: " + form.get("email"),
    "Phone: " + form.get("phone"),
    "Service: " + form.get("service"),
    "Address: " + (form.get("address") || "To be confirmed"),
    "",
    form.get("message"),
  ];
  const recipient = "cleaninggurucarpetcleaning@gmail.com";
  const body = encodeURIComponent(lines.join("\r\n"));
  window.location.href = "mailto:" + recipient + "?subject=" + encodeURIComponent(subject) + "&body=" + body;
});

const gallery = [...document.querySelectorAll("[data-gallery]")];
const galleryDialog = document.querySelector("#gallery-dialog");
const galleryImage = galleryDialog.querySelector("img");
const galleryLabel = galleryDialog.querySelector("[aria-live]");
let currentImage = 0;

function showPhoto(index) {
  currentImage = (index + gallery.length) % gallery.length;
  const item = gallery[currentImage];
  galleryImage.src = item.href;
  galleryImage.alt = item.querySelector("img").alt;
  galleryLabel.textContent = (currentImage + 1) + " / " + gallery.length;
}

gallery.forEach((item, index) => {
  item.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    showPhoto(index);
    galleryDialog.showModal();
  });
});

galleryDialog.querySelectorAll("[data-gallery-step]").forEach((button) => {
  button.addEventListener("click", () => showPhoto(currentImage + Number(button.dataset.galleryStep)));
});

galleryDialog.addEventListener("keydown", (event) => {
  if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
    event.preventDefault();
    showPhoto(currentImage + (event.key === "ArrowLeft" ? -1 : 1));
  }
});

document.querySelectorAll("dialog").forEach((dialog) => {
  dialog.querySelector("[data-close]").addEventListener("click", () => dialog.close());
});

const compactPricing = window.matchMedia("(max-width: 760px)");

document.querySelectorAll(".pricing-card").forEach((card) => {
  const trigger = card.querySelector(".pricing-toggle");
  const detail = card.querySelector(".pricing-detail");
  const close = card.querySelector(".pricing-close");
  let mode = null;
  let pointerInside = false;

  function setExpanded(nextMode) {
    mode = nextMode;
    const expanded = mode !== null;
    card.toggleAttribute("data-expanded", expanded);
    trigger.setAttribute("aria-expanded", String(expanded));
    detail.inert = !expanded;
  }

  function closePricing() {
    const returnFocus = detail.contains(document.activeElement);
    setExpanded(null);
    if (returnFocus) trigger.focus({ preventScroll: true });
  }

  function openLinkedService() {
    if (window.location.hash === "#" + card.id) setExpanded("linked");
  }

  card.setAttribute("data-pricing-ready", "");
  setExpanded(null);
  openLinkedService();

  card.addEventListener("pointerenter", (event) => {
    pointerInside = event.pointerType === "mouse";
    if (pointerInside && !compactPricing.matches && !mode && !card.contains(document.activeElement)) {
      setExpanded("hover");
    }
  });

  card.addEventListener("pointerleave", () => {
    pointerInside = false;
    if (mode === "hover" && !detail.contains(document.activeElement)) closePricing();
  });

  trigger.addEventListener("focus", () => {
    if (mode && !compactPricing.matches) setExpanded(null);
  });

  trigger.addEventListener("click", () => {
    if (mode && mode !== "hover") {
      closePricing();
    } else {
      setExpanded("button");
      if (!compactPricing.matches) close.focus({ preventScroll: true });
    }
  });

  close.addEventListener("click", closePricing);

  card.addEventListener("focusout", (event) => {
    if (mode === "hover" && !pointerInside && !card.contains(event.relatedTarget)) setExpanded(null);
  });

  card.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mode && !document.querySelector("dialog[open]")) closePricing();
  });

  window.addEventListener("hashchange", openLinkedService);
});

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const motionStyle = getComputedStyle(document.documentElement);
const motionEasing = motionStyle.getPropertyValue("--ease-out").trim();
const disclosureDuration = Number.parseFloat(motionStyle.getPropertyValue("--motion"));

document.querySelectorAll(".faq-list details").forEach((disclosure) => {
  const summary = disclosure.querySelector("summary");
  const answer = disclosure.querySelector(".faq-answer");
  let animation;

  function finishDisclosure(expanded) {
    disclosure.open = expanded;
    disclosure.removeAttribute("data-closing");
    animation?.cancel();
    animation = undefined;
  }

  summary.addEventListener("click", (event) => {
    if (typeof answer.animate !== "function") return;
    event.preventDefault();

    const expanded = !disclosure.open || disclosure.hasAttribute("data-closing");
    if (reducedMotion.matches) {
      finishDisclosure(expanded);
      return;
    }

    const startHeight = disclosure.open ? answer.getBoundingClientRect().height : 0;
    animation?.cancel();
    disclosure.open = true;
    disclosure.toggleAttribute("data-closing", !expanded);
    const endHeight = expanded ? answer.scrollHeight : 0;
    if (Math.abs(endHeight - startHeight) < 1) {
      finishDisclosure(expanded);
      return;
    }

    const nextAnimation = answer.animate(
      { height: [startHeight + "px", endHeight + "px"] },
      { duration: disclosureDuration, easing: motionEasing, fill: "both" }
    );
    animation = nextAnimation;
    nextAnimation.onfinish = () => {
      if (animation === nextAnimation) finishDisclosure(expanded);
    };
  });
});

if (!reducedMotion.matches && "IntersectionObserver" in window) {
  const reveal = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("entering");
      reveal.unobserve(entry.target);
    }
  }, { rootMargin: "0px 0px 24px 0px" });

  document.querySelectorAll(".block, .process-feature, .extra-services, .process-page, .about-panel, .policy-card, .footer-art").forEach((section) => {
    if (section.matches(".footer-art") || section.getBoundingClientRect().top > window.innerHeight) reveal.observe(section);
  });
}
