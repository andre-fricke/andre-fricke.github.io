# Search, profile and acquisition review

Review date 2026-12-18. Production measurements below describe the original site before release. Search account verification and indexing requests are separate from deployment. No analytics were installed.

## Baseline and priorities

The repository serves hand-written static HTML via GitHub Pages. It had a German homepage, anchor navigation, two bilingual legal documents, a local stylesheet, JavaScript translations stored via localStorage, and a mailto form. English copy, professional links, references and the experience count depended on JavaScript. German content was already mostly readable in the HTML. The portrait already used a WebP source, the fonts were system fonts and most assets were local. No existing build, tests, linter, dependency manifest or deployment workflow was present. The Pages publication branch and account settings were not inspected.

Live HTTP checks found a 301 from both HTTP and HTTPS www to the HTTPS apex, a 200 homepage, and 404 responses for robots.txt, sitemap.xml and an unknown path. The apex matches CNAME. The HTML response advertised 600 seconds of caching and an ETag. No CSP, HSTS, Permissions-Policy, X-Content-Type-Options or framing header was observed on the homepage. The full profile URL responded with 200. Basic title and description tags, a relative social image and an isolated Person record were present. There were no canonical links, independent language URLs or reciprocal language annotations.

1. **Keep the full profile available.** The owner approved the complete German V11 profile for public download, including the personal information in that document. Its original URL and bytes are preserved. The primary action on all eight indexable pages links to it. Reference letters are available by request.
2. **Make the offer discoverable.** Render both existing localisations, link concrete services to evidence, and provide permanent page identities, crawler rules and a sitemap.
3. **Make enquiries easier.** Keep direct email, phone and the marketplace link, show availability early, and give detail pages a project-specific email subject. Check keyboard, mobile, speed and crawlability before release.

## Implemented content map

| Path | Search intent | Evidence and conversion |
| --- | --- | --- |
| `/` | AWS Freelancer Hannover, DevOps Freelancer Deutschland, AWS DevOps Engineer Freelancer | Existing German profile, location, timeline, availability, direct contact and public PDF |
| `/en/` | Senior AWS Cloud Engineer, freelance platform engineer, remote AWS consultant in Germany | English profile with the same project history and enquiry options |
| `/en/aws-platform/` | Cloud architect, Kubernetes and EKS freelancer, ECS and Fargate, AWS cloud migration and FinOps | TUI platform ownership and approximately 25% lower AWS costs, BMW account migration |
| `/en/infrastructure-as-code/` | Terraform freelancer, AWS CDK consultant, infrastructure testing | DB Regio and BMW, TypeScript, IaC tests, state boundaries |
| `/en/devops/` | GitLab CI/CD freelancer, GitOps, observability and MSK / Kafka engineering | TUI delivery, BMW telemetry, DB Regio connector |
| `/en/amazon-bedrock/` | Amazon Bedrock freelancer, AI agents, LLM integration and DevOps automation | DB Regio pipeline diagnosis, proposed fixes, configuration comparison and code analysis |
| `/en/projects/` | Past roles, outcomes and industry experience | Five anchored cases cover Deutsche Bahn, BMW, TUI, HDI and Volkswagen Financial Services |
| `/en/skills/` | Recruiter screening by technology and practical experience | Twelve categories, 111 V11 assessments, searchable tables, explicit levels and project links |

The new detail pages are in English. German and English homepages link to them. Only actual translated pairs have reciprocal de, en and x-default links. The original German paths and fragment IDs remain. Contact stays at `#kontakt` on each profile. There are no separate city pages. Client names denote past work. The TUI result is an approximate historical outcome. Services describe proposed ways of working separately from completed projects. Combined V11 ratings remain grouped. Each table row contains a named skill and a data value from 1 (basic or occasional practice) to 3 (extensive practice). The category's linked project illustrates relevant experience without attributing every listed technology to that client.

Update both localised entries in `AVAILABILITY` in `tools/build.py`, then run the README workflow. The initial setting reflects immediate, remote-first availability. No weekly capacity or onsite commitment is assumed. The experience count now starts in November 2012 instead of the November 2014 project. The project form becomes available only once its submit handler is installed. It composes a local email and never confirms delivery. People without JavaScript or a configured email application can copy the address or use the phone number.

## Rendering and metadata

A small standard-library generator produces the checked-in site. Browsers receive complete HTML, including the archive, credential links and business profiles. The language switch links to real URLs and uses no storage. Each page has a title, description, canonical, absolute Open Graph and Twitter image references and local assets. The two versions of each legal document keep noindex and are excluded from the sitemap. GitHub Pages still handles the existing host redirects and unknown paths. Clean directory URLs are used throughout. An explicit index.html URL has the directory canonical. No published HTML route was moved. Retired document paths should return 404 after release.

Each indexable page contains a JSON-LD graph with stable `/#person` and `/#website` identifiers. Both profile pages use [ProfilePage](https://developers.google.com/search/docs/appearance/structured-data/profile-page) with the person as main entity. Detail pages use WebPage and BreadcrumbList. Each service page describes a [Service](https://schema.org/Service) provided by that person in Germany. The [ProfessionalService](https://schema.org/ProfessionalService) type is deprecated. The cases form a collection, and the short client questions sit within service descriptions. Article and FAQPage would misrepresent the primary purpose of these pages. No employer, reviews, endorsement, residential address or rating markup is asserted.

Only freelancermap returned a clearly matching public name and role during link checks. It is the sameAs reference. LinkedIn refused automation, GULP served a generic Randstad title, and freelance.de returned a role title. Their existing links remain for users. Confirm the destinations manually before adding structured identity links. The old XING URL returned 404 and was removed. No GitHub identity was inferred from repository ownership.

## Project logos

Client names identify past projects. Reference artwork needs a separate review for this commercial site. A download link alone does not establish permission. The project strip and cards use the five original client logos. Permission for this use remains to be verified.

| Company | Evidence and action |
| --- | --- |
| Deutsche Bahn | [The DB brand portal](https://marketingportal.extranet.deutschebahn.com/marketingportal/Marke-und-Design/Basiselemente/Logo/Rechtliches) describes a written reference licence. Request it from markenrecht@deutschebahn.com and copy the project contact if possible. |
| BMW | [BMW Group MediaPool terms](https://mediapool.bmwgroup.com/download/edown/common/info?actEvent=mediaRights) call for prior written permission for outside companies. |
| TUI | [The French brand portal](https://brand.tui.fr/telechargement.html) provides downloads. No permission for commercial portfolio use was identified there. [TUI Group](https://www.tuigroup.com/en/imprint) restricts commercial reuse of its own site materials. |
| HDI | [HDI's legal notice](https://www.hdi.de/impressum/) provides no general portfolio licence. [The Commons artwork record](https://commons.wikimedia.org/wiki/File:HDI_Versicherung-logo.svg) flags possible trademark restrictions. |
| Volkswagen Financial Services | [The Commons artwork record](https://commons.wikimedia.org/wiki/File:Volkswagen_Financial_Services_logo.svg) flags possible trademark restrictions. No portfolio licence was found in the [company notice](https://www.vwfs.de/metaseiten/impressum.html). |

For each client, specify the project, dates, public URLs, placement beside the project description and absence of any endorsement when requesting permission. Confirm which asset and how long it may be displayed. Keep correspondence outside the repository. No requests have been sent.

Both profile pages load the original SVGs locally in the project strip and project cards. The strip links to the corresponding case studies. Edit `CLIENT_LOGOS` in `tools/build.py` to replace an asset or remove a mapping to show the client name instead. Rebuild both languages and review any unused files in the public directory.

## Crawler policy

The root robots file lists search engines, inspection tools, link previews and user agents allowed to retrieve the public pages. It excludes generator files, documentation and the credential directory from those groups. It denies other agents by default. Review additional agents individually, including third-party testing tools. Robots directives are voluntary. A blocked URL can still appear in search results or be fetched directly. They provide no confidentiality.

- [Google Search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) favours useful crawlable pages, normal indexing and snippet eligibility. Googlebot can fetch the public site. [Google-Extended](https://developers.google.com/crawling/docs/google-extended) is disallowed for covered training and non-Search grounding. This can reduce exposure in separate Gemini experiences.
- [OpenAI](https://developers.openai.com/api/docs/bots) distinguishes OAI-SearchBot for search, ChatGPT-User for requested visits and GPTBot for potential model training. The first two are listed for access and GPTBot is denied. [Perplexity](https://docs.perplexity.ai/guides/bots) similarly distinguishes PerplexityBot from Perplexity-User. User-initiated visits may bypass robots rules.
- Bingbot can crawl. Under [Microsoft's legacy policy](https://blogs.bing.com/webmaster/2023/9/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat/), the Bing-specific nocache meta tag limits answer display and potential training use to URL, title and snippet. This temporarily limits Copilot visibility and does not exclude all snippet use. The site also denies `__usage_ai-training`. [Microsoft's transition plan](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) announces enforcement of the new preference from 1 February 2027 as pages are crawled, with old training controls ending 1 March 2027. Verify adoption and recrawl before retiring nocache. No separate grounding restriction is intended for public pages.
- The generated [llms.txt](/llms.txt) is an experimental, public navigation guide. Google says it ignores this file for Search. No ranking improvement, citation or indexing is implied.

## Measurements and tests

The production apex HEAD request returned a cached first byte in 64 ms. Following the www redirect took 559 ms to the final first byte in one run. These are isolated network samples. The new site has no production measurements.

The following measurements predate restoration of the client logos. The local comparison used Playwright with Chromium Headless Shell 151, a loopback HTTP server, three new browser contexts per viewport per version, no throttling, and a 1.45-second wait after load. The baseline used the original homepage, CSS, JS and visual assets. Each row gives the median from Navigation Timing and PerformanceObserver, rounded to milliseconds. The CLS column sums initial layout shifts without recent input.

| Profile | Viewport | TTFB | LCP | CLS |
| --- | --- | ---: | ---: | ---: |
| Original | 390 × 900 | 1.8 ms | 84 ms | 0 |
| Updated | 390 × 900 | 3.3 ms | 104 ms | 0 |
| Original | 1440 × 900 | 1.4 ms | 116 ms | 0 |
| Updated | 1440 × 900 | 1.4 ms | 124 ms | 0 |

The local median LCP increased by 20 ms on mobile and 8 ms on desktop. These short unthrottled tests cannot establish a production speedup or regression. The updated mobile interaction sample (menu, navigation, archive, PDF and Escape) reported Event Timing durations up to 24 ms. This is a lab observation. Field INP is unknown. Check the [Core Web Vitals targets](https://web.dev/articles/defining-core-web-vitals-thresholds/) at the 75th percentile by device when field data becomes available. Aim for LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1.

The homepage script dropped from 24,131 to 7,982 bytes uncompressed. The German HTML grew from 37,098 to 40,010 bytes and CSS from 42,312 to 46,330 bytes. The browser no longer builds the references or translates the page at load. The hero is visible before scroll observers run. The existing 1080-pixel WebP portrait has explicit dimensions and high fetch priority. The badge is lazy-loaded. The current project strip and cards lazy-load the five local client logos. The German PDF is requested only when selected. No external fonts or runtime libraries were introduced. Caching is host-controlled.

- Offline tests cover all twelve HTML pages, internal destinations and anchors, metadata, reciprocal alternates, graph syntax and key relationships, sitemap membership, sampled robots rules, rating counts and the two approved PDF hashes. They do not constitute third-party schema certification.
- Browser checks at widths 320, 390, 768, 840 and 1440 covered content overflow. At 390 and 1440, axe-core 4.10.3 reported no violations on the final pages with reduced motion. The mobile navigation fallback was adjusted after an intermediate layout shift. Desktop and mobile screenshots were inspected. No exhaustive accessibility or device claim is made.
- The mobile menu, archive, credential dialog and language change with section retention were exercised. With JavaScript disabled, the mobile menu links, earlier projects and contacts were visible and the form stayed hidden. All eight profile download buttons delivered the exact V11 file in Chromium. Both mailto encoders were tested with mock data and special characters. No email was sent. No Lighthouse score or field data is available.

## Release and manual setup

1. **Verify the public download.** The live download and the approved local master profile matched by SHA-256 on 18 December 2026. Preserve the URL and confirm all six pages are present after release. Review the content of any future replacement before updating its test hash. Keep the separate recommendation letters off the public site unless approved. Check retired letter URLs for 404s and consider cached copies and repository history separately.
2. **Review legal and hosting details.** The legal pages keep the existing owner and contact details and identify GitHub Pages. [GitHub describes IP logging for security](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Confirm actual providers, email handling, retention, lawful bases, data transfers, regulator details and whether tax, professional or registration information is applicable. Review the German and English wording, including the English hosting paragraph on the German page, against [DDG § 5](https://www.gesetze-im-internet.de/ddg/__5.html) and [GDPR Article 13](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). Obtain qualified review. Compliance has not been certified.
3. **Check hosting controls.** Run the README checks and review the Pages publishing source, HTTPS enforcement and intended files. The meta CSP restricts sources, form posts, base URLs and connections. Referrers are suppressed. No tracking, cookies, browser storage or remote resources are used by the site code. Check headers after publication. If the deployment layer supports headers, test CSP frame-ancestors, nosniff, Permissions-Policy and HSTS with the actual domain and subdomains before rollout. Keep same-origin certificate previews working.
4. **Verify ownership.** For [Google Search Console](https://support.google.com/webmasters/answer/9008080), prefer a Domain property for andre-fricke.de with the supplied DNS record. Alternatively use the exact HTTPS URL-prefix property and copy only the public verification meta content into `VERIFY` in `tools/build.py`. In [Bing Webmaster Tools](https://www.bing.com/webmasters/), import the verified site or add the apex and supply the public msvalidate.01 value. Leave unused entries empty. Rebuild and publish via the owner's normal process before clicking Verify. Keep records or tags in place. Never commit account credentials.
5. **Validate the deployed site.** Check HTTP/HTTPS, www, both homepages, all detail paths, legal noindex, old downloads and a random 404. Fetch robots.txt and sitemap.xml. Submit `https://andre-fricke.de/sitemap.xml` in both consoles. Use URL Inspection, live rendering, [Schema Markup Validator](https://validator.schema.org/) and [Rich Results Test](https://search.google.com/test/rich-results) on the profiles and one service. Check selected canonicals, snippets and social previews. Submit important pages for recrawl where appropriate.
6. **Optional IndexNow.** This small, infrequently changing site can start with sitemap discovery. For frequent updates follow the [IndexNow protocol](https://www.indexnow.org/documentation), provision a public host verification file, verify it returns 200, then notify changed URLs only after successful publication. No key or submission hook is active.

## Follow-up measurement

Record a baseline after release and review monthly. Compare non-branded and branded impressions, clicks, CTR, query clusters, landing pages, country and device in both consoles. Review Bing AI citations where available. Sample the same German and English buyer questions each month and record the cited URL, date, service and factual accuracy. Treat this as qualitative monitoring. Track qualified enquiries and signed engagements separately in an existing private business log. Use the project subject and a voluntary referral question. A mailto click alone does not demonstrate a sent enquiry. No tracking approval is assumed.

Review availability with each booking, the credential before 18 December 2027 and crawler policies quarterly. Prioritise future language versions and new case studies using actual query and lead evidence. Publish technical articles only when there is original, cleared material with appropriate primary sources.
