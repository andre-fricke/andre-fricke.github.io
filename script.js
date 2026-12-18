const showToast = (message) => {
  const toast = document.querySelector("[data-toast]");
  if (!toast) return;
  window.clearTimeout(showToast.timeout);
  toast.textContent = message;
  toast.classList.add("is-visible");
  showToast.timeout = window.setTimeout(() => toast.classList.remove("is-visible"), 3600);
};

const initialiseHeader = () => {
  const header = document.querySelector("[data-header]");
  const menuButton = document.querySelector("[data-menu-toggle]");
  const navigation = document.querySelector("[data-nav]");
  const links = [...document.querySelectorAll(".main-nav a")];

  const updateHeader = () => header?.classList.toggle("is-scrolled", window.scrollY > 28);
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  const closeMenu = () => {
    menuButton?.setAttribute("aria-expanded", "false");
    navigation?.classList.remove("is-open");
    document.body.classList.remove("menu-open");
  };

  menuButton?.addEventListener("click", () => {
    const willOpen = menuButton.getAttribute("aria-expanded") !== "true";
    menuButton.setAttribute("aria-expanded", String(willOpen));
    navigation?.classList.toggle("is-open", willOpen);
    document.body.classList.toggle("menu-open", willOpen);
  });

  header.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
  window.matchMedia("(max-width: 820px)").addEventListener("change", closeMenu);
  document.querySelectorAll(".language-switch a").forEach((link) => {
    link.addEventListener("click", () => { link.hash = location.hash; });
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menuButton?.getAttribute("aria-expanded") === "true") {
      closeMenu();
      menuButton.focus();
    }
  });
  header.addEventListener("focusout", (event) => {
    if (!header.contains(event.relatedTarget)) closeMenu();
  });
  if (!("IntersectionObserver" in window)) return;
  const sections = [...document.querySelectorAll("main section[id]")];
  const activeObserver = new IntersectionObserver(
    (entries) => {
      const visible = entries
        .filter((entry) => entry.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      links.forEach((link) => link.classList.toggle("is-active", link.hash === `#${visible.target.id}`));
    },
    { rootMargin: "-30% 0px -60%", threshold: [0, 0.1, 0.5] },
  );
  sections.forEach((section) => activeObserver.observe(section));
};

const initialiseReveal = () => {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const items = document.querySelectorAll(".reveal");

  items.forEach((item) => {
    if (item.dataset.revealDelay) item.style.setProperty("--reveal-delay", `${item.dataset.revealDelay}ms`);
  });

  if (reducedMotion || !("IntersectionObserver" in window)) {
    items.forEach((item) => item.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries, revealObserver) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        revealObserver.unobserve(entry.target);
      });
    },
    { rootMargin: "0px 0px -8%", threshold: 0.08 },
  );
  items.forEach((item) => observer.observe(item));
};

const initialiseArchive = () => {
  const archive = document.querySelector("#project-archive");
  const button = document.querySelector("[data-archive-toggle]");
  if (!archive || !button) return;

  button.hidden = false;
  archive.hidden = true;
  button.addEventListener("click", () => {
    archive.hidden = !archive.hidden;
    button.setAttribute("aria-expanded", String(!archive.hidden));
    button.querySelector("span").textContent = archive.hidden ? button.dataset.show : button.dataset.hide;
    if (!archive.hidden) archive.querySelector("article")?.focus({ preventScroll: true });
  });
};

const initialisePdfDialog = () => {
  const dialog = document.querySelector("[data-pdf-dialog]");
  const frame = dialog?.querySelector("[data-pdf-frame]");
  const title = dialog?.querySelector("[data-pdf-title]");
  const download = dialog?.querySelector("[data-pdf-download]");
  if (!dialog || !frame || !title || !download) return;

  document.addEventListener("click", (event) => {
    const button = event.target.closest("[data-pdf-open]");
    if (!button) return;
    if (!dialog.showModal || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const file = button.href;
    title.textContent = button.dataset.pdfName;
    frame.src = file;
    download.href = file;
    dialog.showModal();
    document.body.classList.add("dialog-open");
  });

  const close = () => {
    dialog.close();
    frame.src = "about:blank";
    document.body.classList.remove("dialog-open");
  };

  dialog.querySelector("[data-dialog-close]")?.addEventListener("click", close);
  dialog.addEventListener("click", (event) => {
    const bounds = dialog.getBoundingClientRect();
    const outside = event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom;
    if (outside) close();
  });
  dialog.addEventListener("close", () => {
    frame.src = "about:blank";
    document.body.classList.remove("dialog-open");
  });
};

const initialiseContactForm = () => {
  const form = document.querySelector("[data-contact-form]");
  if (!form) return;

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;

    const data = new FormData(form);
    const value = (name) => String(data.get(name) || "").trim();
    const language = document.documentElement.lang;
    const isEnglish = language === "en";
    const subject = isEnglish
      ? `Project inquiry${value("company") ? ` · ${value("company")}` : ""}`
      : `Projektanfrage${value("company") ? ` · ${value("company")}` : ""}`;

    const lines = isEnglish
      ? [
          "Hello André,",
          "",
          "I would like to discuss the following project with you:",
          "",
          `Name: ${value("name")}`,
          `Company: ${value("company") || "—"}`,
          `Email: ${value("email")}`,
          `Phone: ${value("phone") || "—"}`,
          `Project focus: ${value("focus") || "—"}`,
          `Preferred start: ${value("start") || "—"}`,
          "",
          "Project brief:",
          value("message"),
          "",
          "Kind regards",
          value("name"),
        ]
      : [
          "Hallo André,",
          "",
          "ich möchte folgendes Projekt mit dir besprechen:",
          "",
          `Name: ${value("name")}`,
          `Unternehmen: ${value("company") || "—"}`,
          `E-Mail: ${value("email")}`,
          `Telefon: ${value("phone") || "—"}`,
          `Projektfokus: ${value("focus") || "—"}`,
          `Gewünschter Start: ${value("start") || "—"}`,
          "",
          "Projektbeschreibung:",
          value("message"),
          "",
          "Viele Grüße",
          value("name"),
        ];

    const mailto = `${document.querySelector(".direct-contact a[href^='mailto:']").href}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\r\n"))}`;
    window.location.href = mailto;
    showToast(isEnglish ? "Your email application is opening." : "Ihr E-Mail-Programm wird geöffnet.");
  });
  form.hidden = false;
};

const today = new Date();
const years = today.getFullYear() - 2012 - (today.getMonth() < 10 ? 1 : 0);
document.querySelectorAll("[data-enterprise-years]").forEach((element) => {
  element.textContent = years;
});
document.querySelector("[data-current-year]").textContent = today.getFullYear();

document.documentElement.classList.add("js");
initialiseContactForm();
initialiseHeader();
initialisePdfDialog();
initialiseArchive();
initialiseReveal();
