"""Generate checked-in HTML for GitHub Pages with the Python standard library."""
from datetime import date
from html import escape as esc
import json
from pathlib import Path
from string import Template
from urllib.parse import quote

from content import PROJECTS, SERVICES, SKILLS

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
BASE = "https://" + (ROOT / "CNAME").read_text().strip()
NAME = "André Fricke"
ROLE = "Senior AWS DevOps & AI Platform Engineer"
EMAIL = "fricke.andre@gmail.com"
PHONE = "+49 170 6100 402"
TEL = PHONE.replace(" ", "")
PROFILE = "/assets/documents/Andre_Fricke_Profil.pdf"
CERT = "/assets/recommendations/Andre_Fricke_AIFM.pdf"
PROFILES = json.loads((TOOLS / "profiles.json").read_text())
COPY = {lang: json.loads((TOOLS / f"{lang}.json").read_text()) for lang in ("de", "en")}
AVAILABILITY = {
    "de": {"availabilityStatus": "Ab sofort verfügbar", "workMode": "Remote", "region": "Region Hannover, Deutschland"},
    "en": {"availabilityStatus": "Available now", "workMode": "Remote first", "region": "Hannover region, Germany"},
}
VERIFY = {"google-site-verification": "", "msvalidate.01": ""}
TOPICS = ["Amazon Web Services", "DevOps", "Platform Engineering", "Kubernetes", "Amazon EKS",
          "Amazon ECS", "AWS Fargate", "Terraform", "AWS CDK", "GitLab CI/CD", "GitOps",
          "Observability", "Cloud Migration", "FinOps", "Apache Kafka", "Amazon MSK",
          "Python", "Java", "TypeScript", "Amazon Bedrock", "AI Agents", "LLM Integration"]
PERSON = BASE + "/#person"
SITE = BASE + "/#website"
PATHS = []


def write(path, text):
    out = ROOT / path.lstrip("/")
    if path.endswith("/"):
        out /= "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(line.rstrip() for line in text.rstrip().splitlines()) + "\n", encoding="utf-8")


def home(lang):
    return "/" if lang == "de" else "/en/"


def languages(lang, suffix=""):
    items = []
    for code in COPY:
        current = ' aria-current="page"' if lang == code else ""
        items.append(f'<a href="{home(code)}{suffix}" hreflang="{code}" lang="{code}"{current}>{code.upper()}</a>')
    return '<nav class="language-switch" aria-label="Language">' + ' / '.join(items) + '</nav>'


def graph(path, title, description, lang, service, label):
    url = BASE + path
    person = {"@id": PERSON, "@type": "Person", "name": NAME, "jobTitle": ROLE, "url": BASE + "/",
              "image": BASE + "/assets/profilfoto.png", "email": EMAIL, "knowsAbout": TOPICS,
              "knowsLanguage": ["de", "en"], "sameAs": [PROFILES["freelancermap"]],
              "hasCredential": {"@type": "EducationalOccupationalCredential",
                                "name": "B.Sc. Information Management and Information Technology"}}
    web = {"@id": SITE, "@type": "WebSite", "url": BASE + "/", "name": NAME,
           "inLanguage": ["de", "en"], "publisher": {"@id": PERSON}}
    page = {"@id": url + "#page", "@type": "WebPage", "name": title, "description": description,
            "inLanguage": lang, "url": url, "isPartOf": {"@id": SITE}, "about": {"@id": PERSON}}
    nodes = [web, person, page]
    if path == home(lang):
        page.update({"@type": "ProfilePage", "mainEntity": {"@id": PERSON}})
    else:
        page["breadcrumb"] = {"@id": url + "#breadcrumbs"}
        nodes.append({"@type": "BreadcrumbList", **page["breadcrumb"], "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": NAME, "item": BASE + "/en/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": url}]})
    if service:
        page["mainEntity"] = {"@id": url + "#service"}
        nodes.append({"@type": "Service", **page["mainEntity"], "provider": {"@id": PERSON},
                      "name": label, "url": url, "description": description, "areaServed": "Germany"})
    return json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, indent=2)


def page(path, title, description, body, lang="en", *, label="", service=False, legal=False):
    url = BASE + path
    profile = path == home(lang)
    image = BASE + "/assets/profilfoto.png"
    alt = COPY[lang]["portrait"]
    extra = []
    if profile or legal:
        suffix = path[len(home(lang)):]
        for code in ("de", "en", "x-default"):
            ref = home("en" if code == "en" else "de") + suffix
            extra.append(f'<link rel="alternate" hreflang="{code}" href="{BASE}{ref}">')
    if profile:
        extra.extend(f'<meta name="{key}" content="{esc(value)}">' for key, value in VERIFY.items() if value)
    if legal:
        extra.append('<meta name="robots" content="noindex">')
    else:
        PATHS.append(path)
        data = graph(path, title, description, lang, service, label)
        extra.append(f'<script type="application/ld+json">{data}</script>')
    title, description = esc(title), esc(description)
    tags = "\n    ".join(extra)
    scripts = '<script src="/script.js" defer></script>' if profile else ""
    css = "" if profile else ' class="legal-page"'
    write(path, f'''<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'; connect-src 'none'">
    <meta name="referrer" content="no-referrer">
    <meta name="bingbot" content="nocache">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="theme-color" content="#071514">
    <link rel="canonical" href="{url}">
    <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
    <link rel="stylesheet" href="/styles.css">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{url}">
    <meta property="og:locale" content="{"de_DE" if lang == "de" else "en_GB"}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:image" content="{image}">
    <meta property="og:image:alt" content="{alt}">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{image}">
    <meta name="twitter:image:alt" content="{alt}">
    {tags}
  </head>
  <body{css}>
{body.strip()}
    {scripts}
  </body>
</html>''')


def references():
    items = []
    for n, client in enumerate(["TUI InfoTec", "BMW Group", "DB Regio", "CertiProf"], 1):
        title = "Interim employment reference" if n == 1 else "Letter of recommendation"
        action = "Request by email"
        href = f'mailto:{EMAIL}?subject=' + quote(f"Reference request – {client}")
        note = "DevOps Engineer · German"
        attrs = ""
        if n == 4:
            title, action = "AI Foundation Microcredential", "View PDF"
            href, note = CERT, "18 Dec 2026 – 18 Dec 2027"
            attrs = f'data-pdf-open data-pdf-name="{title}"'
        items.append(f'''<article class="document-card">
              <div class="document-sheet">
                <div class="document-type">{client}</div>
                <div class="document-mark">0{n}</div>
                <h3>{title}</h3><p>{note}</p>
              </div>
              <a class="document-action" href="{href}" {attrs} aria-label="{action} · {client}">{action} <span>↗</span></a>
            </article>''')
    return '<div lang="en" class="document-stage">' + "\n".join(items) + '</div>'


def link(slug):
    key, _, anchor = slug.partition("#")
    name = SERVICES[key]["name"] if key in SERVICES else {"skills": "Technical skills", "projects": "Case studies"}[key]
    target = f"/en/{key}/" + ("#" + anchor if anchor else "")
    return f'<a lang="en" class="detail-link" href="{target}">{esc(name)} ↗</a>'


def profile_download(lang):
    label = COPY[lang]["downloadProfile"]
    return f'''<a class="button button-primary profile-download" href="{PROFILE}"
              download="{Path(PROFILE).name}" type="application/pdf" hreflang="de">
              <span>{label} (PDF · DE)</span>
              <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v10m0 0 4-4m-4 4L6 9M4 17h12" /></svg>
            </a>'''


# Remove a mapping to show the project name in both placements.
CLIENT_LOGOS = {
    "db-regio": ("deutsche-bahn.svg", "Deutsche Bahn", 72),
    "bmw": ("bmw-group.svg", "BMW Group", 112),
    "tui": ("tui.svg", "TUI", 96),
    "hdi": ("hdi.svg", "HDI", 80),
    "volkswagen": ("volkswagen-financial-services.svg", "Volkswagen Financial Services", 220),
}


def client_logo(key):
    if key not in CLIENT_LOGOS:
        return f'<strong>{esc(PROJECTS[key][0])}</strong>'
    file, name, width = CLIENT_LOGOS[key]
    return (f'<img class="client-logo" src="/assets/logos/{file}" alt="{esc(name)}" '
            f'width="{width}" height="50" loading="lazy">')


def project_strip():
    links = [f'<a href="/en/projects/#{key}">{client_logo(key)}</a>' for key in PROJECTS]
    return '<div class="client-names">' + "\n".join(links) + '</div>'


def case_link(key):
    return f'<a class="detail-link" href="/en/projects/#{key}">{esc(PROJECTS[key][0])} ↗</a>'


def footer(lang):
    c = COPY[lang]
    return f'''<footer class="site-footer"><div class="section-shell footer-bottom">
    <span>© {date.today().year} {NAME}</span><div>
    <a href="{home(lang)}impressum.html">{c["imprint"]}</a>
    <a href="{home(lang)}datenschutz.html">{c["privacy"]}</a></div>
    <a href="{home(lang)}#kontakt">{c["navContact"]} ↗</a></div></footer>'''


def profiles():
    for lang, c in COPY.items():
        availability = AVAILABILITY[lang]
        details = "{workMode} · {region}".format(**availability)
        heading = esc(ROLE).replace(" &amp; ", "<br> <em>&amp; ") + "</em>"
        labels = {f"service{i}": link(slug) for i, slug in enumerate(SERVICES)}
        body = Template((TOOLS / "home.tmpl").read_text()).substitute(
            **c, **PROFILES, **labels, **availability,
            **{f"logo_{key.replace('-', '_')}": client_logo(key) for key in PROJECTS}, availabilityDetails=details, heading=heading,
            languages=languages(lang), clients=project_strip(), home=home(lang), download=profile_download(lang),
            name=NAME, role=esc(ROLE), email=EMAIL, tel=TEL, phone=PHONE, certificate=CERT,
            references=references(), years=date.today().year - 2012 - (date.today().month < 11), year=date.today().year)
        if lang == "de":
            title = "AWS & DevOps Freelancer Hannover | André Fricke"
            desc = "André Fricke, Senior AWS DevOps & AI Platform Engineer. AWS, Kubernetes, Terraform und Amazon Bedrock. Freiberuflich tätig seit November 2022. Remote."
        else:
            title = "Freelance AWS DevOps & AI Platform Engineer | André Fricke"
            desc = "Hire André Fricke for AWS migration, Terraform, Kubernetes and AI agents for GitLab CI/CD. Remote first from the Hannover region, Germany."
        page(home(lang), title, desc, body, lang)
        for key, name in (("imprint", "impressum"), ("privacy", "datenschutz")):
            content = Template((TOOLS / f"{name}.{lang}.tmpl").read_text()).substitute(email=EMAIL, tel=TEL, phone=PHONE)
            body = f'''<a class="skip-link" href="#legal-content">{c["skipLink"]}</a>
    <header class="site-header"><a class="brand" href="{home(lang)}">← {NAME}</a>
    {languages(lang, name + ".html")}</header>
    <main id="legal-content">{content}</main>{footer(lang)}'''
            page(home(lang) + name + ".html", f'{c[key]} · {NAME}', f'{c[key]} · {NAME} · {ROLE}', body, lang, legal=True)


def detail(slug, name, title, description, intro, content):
    related = "".join(link(key) for key in [*SERVICES, "projects", "skills"] if key != slug)
    c = AVAILABILITY["en"]
    body = f'''<a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header"><a class="brand" href="/en/">← {NAME}</a>
      <a class="legal-back" href="/en/#kontakt">Send project brief ↗</a></header>
    <main id="main">
      <section class="legal-hero"><div class="section-shell">
        <nav class="section-index" aria-label="Breadcrumb"><a href="/en/">{NAME}</a> / {esc(name)}</nav>
        <h1>{esc(name)}</h1><p>{esc(intro)}</p>
      </div></section>
      <div class="section-shell legal-content">
        <aside class="legal-sidebar"><strong>{NAME}, B.Sc.</strong>{esc(ROLE)}
          <p>{c["availabilityStatus"]}<br>{c["workMode"]} · {c["region"]}</p>
          {profile_download("en")}
          <a class="button button-secondary" href="mailto:{EMAIL}?subject={quote('Project inquiry – ' + name)}">Discuss a project ↗</a>
          <a class="detail-link" href="tel:{TEL}">{PHONE}</a>
        </aside>
        <div class="legal-copy">{content}
          <section><h2>Related expertise</h2><div class="related">{related}</div></section>
          <h2>Tell me about your project</h2>
          <p>Send your current stack, the problem you want to solve and your preferred start date to <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="/en/#kontakt">prepare a project brief</a>.</p>
        </div>
      </div>
    </main>{footer("en")}'''
    page(f"/en/{slug}/", f"{title} | {NAME}", description, body, label=name, service=slug in SERVICES)


def details():
    for slug, data in SERVICES.items():
        sections = "".join(f'<section><h2>{esc(h)}</h2><p>{esc(p)}</p></section>' for h, p in data["work"])
        cases = "".join(map(case_link, data["projects"]))
        sections += f'''<section><h2>{esc(data["question"])}</h2><p>{esc(data["answer"])}</p></section>
          <section><h2>Project experience</h2><div class="related">{cases}</div></section>'''
        detail(slug, data["name"], data["title"], data["description"], data["intro"], sections)

    cases = ""
    for key, (client, dates, role, task, work, result, related) in PROJECTS.items():
        cases += f'''<section id="{key}"><h2>{esc(client)}</h2><p class="project-role">{esc(role)} · {dates}</p>
          <p>{esc(task)}</p><p>{esc(work)}</p><p><strong>Outcome</strong> · {esc(result)}</p>{link(related)}</section>'''
    detail("projects", "Engineering case studies", "AWS, AI & DevOps Projects",
           "Explore my work with Deutsche Bahn, BMW, TUI, HDI and Volkswagen Financial Services, from cloud migration and FinOps to GitLab automation.",
           "I started in software development in 2012. After about five years I moved into cloud architecture and operations. I have worked freelance since November 2022.", cases)

    levels = {3: "Extensive practice", 2: "Good working knowledge", 1: "Basic or occasional practice"}
    groups = []
    sections = '<nav class="related" aria-label="Skill categories">'
    for key, (name, project, ratings) in SKILLS.items():
        sections += f'<a href="#{key}">{esc(name)}</a>'
        rows = "".join(f'<tr><th scope="row">{esc(skill)}</th><td><data value="{level}">{levels[level]}</data></td></tr>'
                       for level, skills in ratings.items() for skill in skills)
        groups.append(f'''<section id="{key}"><h2>{esc(name)}</h2>
          <table aria-label="{esc(name)}"><thead><tr><th scope="col">Skill</th><th scope="col">Practice</th></tr></thead>
          <tbody>{rows}</tbody></table>Related project · {case_link(project)}</section>''')
    detail("skills", "Technical skills", "AWS, DevOps & AI Skills Profile",
           "Compare my hands-on experience across AWS networking, security, Kubernetes, Terraform, CI/CD, Kafka, monitoring and LLM integration.",
           "These are my self-assessments. Each entry describes my practical experience on a three-level scale. The project links illustrate the category as a whole.",
           sections + '</nav>' + "".join(groups))


if __name__ == "__main__":
    profiles()
    details()
    urls = "\n".join(f"  <url><loc>{BASE}{path}</loc></url>" for path in PATHS)
    write("/sitemap.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>''')
    links = "\n".join(f'- [{data["name"]}]({BASE}/en/{slug}/)' for slug, data in SERVICES.items())
    write("/llms.txt", f"""# {NAME}, B.Sc. — {ROLE}

> {AVAILABILITY["en"]["workMode"]} · {AVAILABILITY["en"]["region"]}. Enterprise IT since 2012, AWS and DevOps since 2017, freelance since November 2022.

- [German profile]({BASE}/)
- [English profile and availability]({BASE}/en/#kontakt)
{links}
- [Technical skills and self-assessments]({BASE}/en/skills/)
- [Projects]({BASE}/en/projects/): DB Regio (Amazon MSK and GitLab AI agents), BMW (CDK and ECS migration), TUI (EKS and approximately 25% lower AWS costs), HDI (automation), Volkswagen Financial Services (monitoring).

Project requests: {EMAIL}
""")
