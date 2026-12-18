/*
 * Central placeholders to complete before publishing.
 * Add full https:// URLs to enable the social links.
 */
const PROFILE_LINKS = {
  linkedin: "https://www.linkedin.com/in/andr%C3%A9-fricke-71642342b/",
  xing: "https://www.xing.com/profile/Andre_Fricke5",
  gulp: "https://www.gulp.de/gulp2/g/spezialisten/profil/9haudsl9nc",
  freelancermap: "https://www.freelancermap.de/profil/andre-fricke",
  freelance: "https://www.freelance.de/freelancer/272626-Senior-DevOps-Engineer-Developer",
};

/*
 * Recommendation and credential document configuration.
 * 1. Copy each PDF to assets/recommendations/.
 * 2. Add its relative path in `file`.
 * 3. Replace the placeholder title, source and description.
 */
const RECOMMENDATIONS = [
  {
    number: "01",
    file: "assets/recommendations/Arbeitszeugnis_TUI_DevOps_Engineer.pdf",
    source: { de: "TUI InfoTec GmbH", en: "TUI InfoTec GmbH" },
    title: { de: "Zwischenzeugnis · DevOps Engineer", en: "Interim employment reference · DevOps Engineer" },
    description: {
      de: "Zwischenzeugnis aus meiner Tätigkeit als DevOps Engineer bei TUI.",
      en: "Interim employment reference from my time as a DevOps Engineer at TUI (document in German).",
    },
  },
  {
    number: "02",
    file: "assets/recommendations/Empfehlungsschreiben_BMW_Andre_Fricke.pdf",
    source: { de: "BMW Group", en: "BMW Group" },
    title: { de: "Empfehlungsschreiben · DevOps Engineer", en: "Letter of recommendation · DevOps Engineer" },
    description: {
      de: "Empfehlungsschreiben aus meinem Einsatz als DevOps Engineer bei BMW.",
      en: "Letter of recommendation from my engagement as a DevOps Engineer at BMW (document in German).",
    },
  },
  {
    number: "03",
    file: "assets/recommendations/Empfehlungsschreiben_DB_Regio_Andre_Fricke.pdf",
    source: { de: "DB Regio AG", en: "DB Regio AG" },
    title: { de: "Empfehlungsschreiben · DevOps Engineer", en: "Letter of recommendation · DevOps Engineer" },
    description: {
      de: "Empfehlungsschreiben aus meiner Zusammenarbeit mit DB Regio.",
      en: "Letter of recommendation from my engagement with DB Regio (document in German).",
    },
  },
  {
    number: "04",
    file: "assets/recommendations/Andre_Fricke_AIFM.pdf",
    source: { de: "CertiProf", en: "CertiProf" },
    title: { de: "AI Foundation Microcredential (AIFM™)", en: "AI Foundation Microcredential (AIFM™)" },
    description: {
      de: "18.12.2026 – 18.12.2027 · ID 900005414",
      en: "18 Dec 2026 – 18 Dec 2027 · ID 900005414",
    },
  },
];

const translations = {
  en: {
    skipLink: "Skip to content",
    menu: "Menu",
    navProfile: "Profile",
    navExpertise: "Expertise",
    navProjects: "Projects",
    navRecommendations: "References",
    navContact: "Contact",
    contactVia: "Contact via",
    available: "Available now · Remote · Full-time",
    heroIntro: "I have delivered complex enterprise IT projects since 2012, working with Deutsche Bahn, BMW, TUI, Volkswagen and HDI. With around five years of software development experience and a focus on AWS, DevOps and platform engineering since 2017, I combine software engineering with cloud architecture and infrastructure automation.",
    sendInquiry: "Send project brief",
    viewProjects: "View projects",
    downloadProfile: "Download profile (DE)",
    yearsEnterprise: "years enterprise",
    selectedClients: "Selected enterprise projects",
    clientIntro: "Experience in complex, regulated and business-critical environments.",
    brandNote: "Project references from external engagements. The use of trademarks does not imply a current partnership or endorsement.",
    profileKicker: "Engineering with an operator mindset",
    profileTitle: "Development meets<br /><em>platform engineering.</em>",
    profileLead: "I design, build, migrate and operate business-critical applications and cloud platforms in production. I primarily use Terraform, AWS CDK with TypeScript, Kubernetes on EKS, ECS with Fargate and automated CI/CD, GitOps and monitoring solutions. At TUI, I held overall technical and financial responsibility for the central AWS/EKS platform and reduced AWS costs by approximately 25%.",
    profileText: "I work independently and collaborate across development, operations, platform and security teams, as well as with business units, procurement and management. I use Scrum and Kanban and take responsibility for delivering the work defined in service agreements.",
    profileAiText: "I also combine software and platform engineering with AI engineering and LLM integration. At DB Regio, I developed a Python agent using Amazon Bedrock to analyse GitLab CI/CD pipeline failures, create merge requests with proposed fixes and send notifications automatically. I also built a separate agent for automated code analysis. I use AI development tools for implementation, testing and troubleshooting.",
    impactYears: "years of experience in enterprise IT",
    impactSavings: "lower AWS costs on TUI’s central EKS platform",
    impactClients: "major enterprises represented in selected project references",
    expertiseKicker: "Engineering services",
    expertiseTitle: "AWS infrastructure<br /><em>and AI for delivery teams.</em>",
    expertiseSummary: "I help teams move services to AWS, standardise releases and use AI to investigate build failures.",
    servicePlatformTitle: "Cloud & Platform Engineering",
    servicePlatformText: "I design AWS architectures, migrate services to EKS or ECS Fargate and manage upgrades, access controls, scaling and operating costs.",
    serviceIacTitle: "Infrastructure as Code",
    serviceIacText: "I build reusable Terraform modules and AWS CDK stacks in TypeScript. Automated tests check infrastructure changes before deployment.",
    serviceObservabilityTitle: "Delivery & Observability",
    serviceObservabilityText: "I set up CI/CD and GitOps workflows with GitLab, Jenkins, Helm and Flux. Prometheus, Grafana and CloudWatch help teams trace production failures.",
    serviceEnablementText: "I build Python agents with Amazon Bedrock to analyse code and failed pipelines, propose fixes and notify reviewers in their existing GitLab workflow.",
    toolbox: "Technical toolkit",
    toolboxNote: "Proven technology, selected to fit the context.",
    testAutomation: "Test automation",
    qualificationsTitle: "Training &amp; credentials",
    awsTraining: "AWS training & certificates",
    itilDetail: "IT Service Management",
    languagesTitle: "German & English",
    languagesDetail: "German native · English professional proficiency",
    projectsKicker: "Selected project experience",
    projectsTitle: "AWS and AI<br /><em>in production.</em>",
    projectsSummary: "Three projects spanning AI-assisted troubleshooting at DB Regio, service migration at BMW and platform ownership at TUI.",
    dbRole: "DevOps Engineer / Integration Developer",
    dbTitle: "From a failed GitLab pipeline to a proposed fix",
    dbText: "I built a Python agent that uses Amazon Bedrock to analyse pipeline failures, open a merge request with a proposed fix and notify the team. I also automated AWS deployments with Terraform and CDK and built a Spark connector to stream data from S3 to Kafka.",
    bmwTitle: "Moving ECS services between AWS accounts",
    bmwText: "Built AWS infrastructure with CDK and TypeScript/Node.js, migrated ECS services between accounts and provisioned ElastiCache/Redis. Extended Jenkins pipelines with unit and integration tests, plus monitoring and alerting with Grafana, OpenTelemetry, OpenSearch and Thanos.",
    tuiTitle: "Building TUI’s sales platform and cutting AWS costs by 25%",
    tuiText: "I led the architecture and budget for TUI’s central AWS platform. I built the EKS environment, migrated services and standardised deployments with Helm and Flux. By reviewing resource use and adjusting capacity, I reduced AWS costs by about 25%.",
    costReduction: "cost reduction",
    hdiRole: "Product Owner Automation",
    hdiTitle: "Building a new Automic automation landscape",
    hdiText: "Product ownership, technical direction and lead architecture for a new UC4 landscape, including the introduction of Kanban and stakeholder steering.",
    vwRole: "External Developer",
    vwTitle: "Monitoring software for automation processes",
    vwText: "Developed and integrated a monitoring solution for Automic processes using Java, JavaScript and shell scripts.",
    qabelRole: "Software Developer & Team Lead",
    qabelTitle: "Open-source cloud platform and synchronisation service",
    qabelText: "Led a development team and co-developed the central synchronisation service of a cloud platform in C++.",
    showArchive: "Show earlier projects",
    hideArchive: "Hide earlier projects",
    recommendationsKicker: "Recommendations & credentials",
    recommendationsTitle: "References<br /><em>and certification.</em>",
    recommendationsSummary: "Read references from TUI, BMW and DB Regio or view my CertiProf AI Foundation Microcredential.",
    recommendationHint: "<strong>Available directly:</strong> Credentials can be viewed as PDFs on this page and opened separately if needed.",
    contactKicker: "Ready for the next engagement",
    contactTitle: "What does your<br /><em>team need?</em>",
    contactIntro: "Send me your project goal, current stack and preferred start date. You can also call me directly.",
    freelanceExperience: "My freelance engagements in large enterprises have made me familiar with procurement and compliance processes. Clear service agreements and an independently organised working relationship are part of my project preparation.",
    emailLabel: "Email",
    phoneLabel: "Phone",
    availabilityStatus: "Available now",
    availabilityDetails: "Remote · Full-time · On-site by arrangement",
    formName: "Your name *",
    formNamePlaceholder: "First and last name",
    formCompany: "Company",
    formCompanyPlaceholder: "Company / agency",
    formEmail: "Your email *",
    formPhone: "Phone",
    formProjectType: "Project focus",
    formChoose: "Please choose",
    formOther: "Other focus",
    formStart: "Preferred start",
    formStartPlaceholder: "e.g. immediately or by arrangement",
    formMessage: "Project brief *",
    formMessagePlaceholder: "What is the context, objective and operating model?",
    formPrivacy: "I have read the <a href=\"datenschutz.html\">privacy information</a> and would like to send these details by email.",
    openEmail: "Open email with project details",
    formNote: "The form opens your email application with a pre-filled message. This website does not store your input.",
    imprint: "Legal notice",
    privacy: "Privacy",
    backToTop: "Back to top",
    openPdfNew: "Open PDF separately",
  },
};

const state = {
  language: "de",
  originals: new Map(),
  originalHtml: new Map(),
  originalPlaceholders: new Map(),
};

const getStoredLanguage = () => {
  try {
    return localStorage.getItem("af-language");
  } catch {
    return null;
  }
};

const storeLanguage = (language) => {
  try {
    localStorage.setItem("af-language", language);
  } catch {
    // The page still works when local storage is unavailable.
  }
};

const rememberOriginalContent = () => {
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    state.originals.set(element, element.textContent);
  });
  document.querySelectorAll("[data-i18n-html]").forEach((element) => {
    state.originalHtml.set(element, element.innerHTML);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    state.originalPlaceholders.set(element, element.getAttribute("placeholder") || "");
  });
};

const translateElement = (element, mode) => {
  const key = element.dataset[mode];
  const translated = translations.en[key];

  if (mode === "i18n") {
    element.textContent = state.language === "en" && translated ? translated : state.originals.get(element);
  } else if (mode === "i18nHtml") {
    element.innerHTML = state.language === "en" && translated ? translated : state.originalHtml.get(element);
  } else if (mode === "i18nPlaceholder") {
    element.setAttribute(
      "placeholder",
      state.language === "en" && translated ? translated : state.originalPlaceholders.get(element),
    );
  }
};

const escapeHtml = (value) =>
  String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");

const renderRecommendations = () => {
  const stage = document.querySelector("[data-recommendations]");
  if (!stage) return;

  const language = state.language;
  const actionText = language === "en" ? "View PDF" : "PDF ansehen";
  const placeholderText = language === "en" ? "PDF placeholder" : "PDF-Platzhalter";

  stage.innerHTML = RECOMMENDATIONS.map((recommendation) => {
    const hasFile = Boolean(recommendation.file);
    const title = recommendation.title[language] || recommendation.title.de;
    const source = recommendation.source[language] || recommendation.source.de;
    const description = recommendation.description[language] || recommendation.description.de;
    const action = hasFile
      ? `<button class="document-action" type="button" data-pdf-open="${escapeHtml(recommendation.file)}" data-pdf-name="${escapeHtml(title)}"><span>${actionText}</span><span aria-hidden="true">↗</span></button>`
      : `<div class="document-action"><span>${placeholderText}</span><span aria-hidden="true">＋</span></div>`;

    return `
      <article class="document-card${hasFile ? "" : " is-placeholder"}">
        <div class="document-sheet">
          <div class="document-type"><span>${escapeHtml(source)}</span><span>PDF</span></div>
          <div class="document-mark">${escapeHtml(recommendation.number)}</div>
          <h3>${escapeHtml(title)}</h3>
          <p>${escapeHtml(description)}</p>
        </div>
        ${action}
      </article>`;
  }).join("");
};

const updateArchiveButton = () => {
  const archive = document.querySelector("#project-archive");
  const button = document.querySelector("[data-archive-toggle]");
  if (!archive || !button) return;

  const isOpen = !archive.hidden;
  const key = isOpen ? "hideArchive" : "showArchive";
  const label = button.querySelector("[data-i18n]");
  label.textContent = state.language === "en" ? translations.en[key] : isOpen ? "Frühere Projekte ausblenden" : "Frühere Projekte anzeigen";
  button.setAttribute("aria-expanded", String(isOpen));
};

const originalDescription = document.querySelector('meta[name="description"]')?.content;
const updateMetadata = () => {
  const description = document.querySelector('meta[name="description"]');
  if (description) {
    description.content = state.language === "en"
      ? "André Fricke, freelance Senior AWS DevOps & AI Platform Engineer. AWS migrations, Kubernetes, Terraform and AI agents for GitLab CI/CD using Amazon Bedrock."
      : originalDescription;
  }
};

const setLanguage = (language) => {
  state.language = language === "en" ? "en" : "de";
  document.documentElement.lang = state.language;
  storeLanguage(state.language);

  document.querySelectorAll("[data-i18n]").forEach((element) => translateElement(element, "i18n"));
  document.querySelectorAll("[data-i18n-html]").forEach((element) => translateElement(element, "i18nHtml"));
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => translateElement(element, "i18nPlaceholder"));

  document.querySelectorAll("[data-language]").forEach((button) => {
    const isActive = button.dataset.language === state.language;
    button.classList.toggle("is-active", isActive);
    button.setAttribute("aria-pressed", String(isActive));
  });

  renderRecommendations();
  updateArchiveButton();
  updateMetadata();
};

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

  links.forEach((link) => link.addEventListener("click", closeMenu));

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

const initialiseSocialLinks = () => {
  document.querySelectorAll("[data-social]").forEach((link) => {
    const url = PROFILE_LINKS[link.dataset.social];
    if (url) {
      link.href = url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.removeAttribute("aria-disabled");
      return;
    }

    link.addEventListener("click", (event) => {
      event.preventDefault();
      showToast(state.language === "en" ? "This profile link will be added soon." : "Dieser Profil-Link wird noch ergänzt.");
    });
  });
};

const initialiseArchive = () => {
  const archive = document.querySelector("#project-archive");
  const button = document.querySelector("[data-archive-toggle]");
  if (!archive || !button) return;

  button.addEventListener("click", () => {
    archive.hidden = !archive.hidden;
    updateArchiveButton();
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
    const file = button.dataset.pdfOpen;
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
    const language = state.language;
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

    const mailto = `mailto:fricke.andre@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\r\n"))}`;
    window.location.href = mailto;
    showToast(isEnglish ? "Your email application is opening." : "Ihr E-Mail-Programm wird geöffnet.");
  });
};

const initialiseLanguageButtons = () => {
  document.querySelectorAll("[data-language]").forEach((button) => {
    button.addEventListener("click", () => setLanguage(button.dataset.language));
  });
};

const initialiseUtilities = () => {
  const today = new Date();
  const start = document.querySelector("[data-enterprise-start]").dateTime;
  const [startYear, startMonth] = start.split("-").map(Number);
  const years = today.getFullYear() - startYear - (today.getMonth() + 1 < startMonth ? 1 : 0);
  document.querySelectorAll("[data-enterprise-years]").forEach((element) => {
    element.textContent = years;
  });
  document.querySelectorAll("[data-current-year]").forEach((element) => {
    element.textContent = today.getFullYear();
  });
  document.querySelector("[data-back-to-top]")?.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
};

rememberOriginalContent();
initialiseHeader();
initialiseReveal();
initialiseSocialLinks();
initialiseArchive();
initialisePdfDialog();
initialiseContactForm();
initialiseLanguageButtons();
initialiseUtilities();
setLanguage(getStoredLanguage() === "en" ? "en" : "de");
