# André Fricke · Senior AWS DevOps & AI Platform Engineer

Static GitHub Pages site for [andre-fricke.de](https://andre-fricke.de/). The repository includes the generated HTML so the host needs no build step. There is no package installation, backend, tracking script or form service.

## Local workflow

Use Python 3.9+ from the repository root. Node.js is optional for checking JavaScript syntax.

```sh
python3 -B tools/build.py
python3 -B tools/check.py
node --check script.js
git diff --check
python3 -m http.server 8080 --bind 127.0.0.1
```

Open [the local site](http://127.0.0.1:8080/). Root-relative paths require HTTP. Review and include both source and output changes when preparing a release. The generator does not delete obsolete pages. Remove obsolete outputs explicitly and plan redirects before changing URLs.

## Editing

| Source | Purpose |
| --- | --- |
| `CNAME`, `tools/build.py` | Host, public contacts, availability in both languages, verification fields, page templates and metadata |
| `tools/home.tmpl`, `tools/de.json`, `tools/en.json` | Shared profile layout and existing localisations |
| `tools/content.py`, `tools/profiles.json` | Services, case studies, skills, public profile links |
| `tools/impressum.*.tmpl`, `tools/datenschutz.*.tmpl` | Legal content |
| `styles.css`, `script.js` | Responsive layout, navigation, archive, credential preview, local email composition |
| `robots.txt` | Explicit crawler policy |
| `tools/check.py` | Offline tests and approved PDF hashes |

Edit trusted source files only. Localisation strings support HTML. Never import untrusted input. Keep all source files safe for public access, including tools and documentation. Do not copy private profiles, reference letters, credentials for site management or unlicensed artwork into this repository. A PDF replacement requires review of all pages, metadata and embedded content before updating the checksum in the test. The owner explicitly approved the complete German V11 master profile for public download. Keep it at `assets/documents/Andre_Fricke_Profil.pdf` as the primary action on both homepages and all six detail pages. The generator links the original file without modifying it. See [the logo review](SEO.md#project-logos) before adding any customer artwork.

Read [SEO.md](SEO.md) for the audit, performance results, release checks and search engine setup.
