# news-automation

## 👑 DIAMOND KING ASSISTANT — AI COLLABORATOR

<div align="center">

**DIAMOND KING ASSISTANT**

AI collaborator for TRTT VOYAGE, working under **ABU TAHER — Human Owner**.

Supports repository research, planning, documentation, implementation assistance, and evidence review within Owner-authorized scope. The human Owner retains final authority; the assistant does not claim human identity, self-approve, merge, or bypass repository rules, required reviews, or security controls.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

[Collaboration charter and working boundaries](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/637)

</div>


A Python news-content automation prototype that reads an RSS item, requests a Bengali editorial rewrite from Google Gemini, and can submit the resulting draft to a Facebook Page and/or Blogger when the required environment variables are present.

## DIAMOND KING ENGINE Mother Record

This repository's canonical portfolio integration record documents its source-backed scope, external-service boundaries, safety gaps, dependencies, verification status and Owner review requirements: [DIAMOND-KING-ENGINE-MOTHER-RECORD.md](docs/DIAMOND-KING-ENGINE-MOTHER-RECORD.md).

## Current implementation

Source inspection of `main.py` found these implemented code paths:

1. Parse a configured RSS feed and select its first entry.
2. Send the original title and summary to a Gemini model for a Bengali rewrite.
3. If Facebook Page configuration is present, submit a Page feed post through the Facebook Graph API.
4. If Blogger configuration is present, submit a Blogger post using the Blogger API.

This describes the current source code only. It does not confirm that the external APIs, credentials, publishing accounts, or end-to-end workflow work.

## Configuration

Set credentials only in an approved local environment or GitHub Actions secrets. Never commit their values.

| Variable | Purpose |
|---|---|
| `PUBLISH_APPROVED` | Explicit opt-in; must be `true` (case-insensitive, without surrounding whitespace) after Owner approval. Unset or any other value stops before RSS, Gemini, Facebook, or Blogger access. |
| `GEMINI_API_KEY` | Google Gemini API access |
| `FB_PAGE_ID` | Facebook Page identifier |
| `FB_ACCESS_TOKEN` | Facebook Page access token |
| `BLOGGER_BLOG_ID` | Blogger blog identifier |
| `BLOGGER_ACCESS_TOKEN` | Blogger API access token |

The RSS feed URL and selected Gemini model are currently hard-coded in `main.py`; they are not yet configurable through environment variables.

Publishing is fail-closed: `main.py` exits before importing provider SDKs or making network requests unless `PUBLISH_APPROVED` is `true` (case-insensitive, without surrounding whitespace). The existing scheduled GitHub Actions workflow does not set this variable, so it remains disabled by default. Set it only after the Owner has approved the publishing process; this flag is an operational gate, not a substitute for human editorial review of each article.

## Dependencies and run

Imports observed in `main.py`:

- `feedparser`
- `google-generativeai`
- `requests`

No pinned dependency manifest was established during this README update. In a disposable development environment, install the imports with:

```bash
python -m pip install feedparser google-generativeai requests
python main.py
```

Execution and external API calls were **NOT TESTED** as part of this documentation change. Do not run with publishing credentials unless the Owner has explicitly approved the test.

## Editorial, privacy and publishing safeguards

- An AI rewrite is not independent fact-checking, legal review, or proof of originality.
- Preserve the original source title, URL, publication date and attribution when adding editorial review.
- Require a human editor to verify facts, wording, copyright, image rights and links before publication.
- The current source can post directly when credentials are present; it does not implement a separate editorial approval gate.
- The Blogger response is not currently checked for a successful HTTP status in the inspected code. Retries, deduplication, rate-limit handling, safe HTML sanitization and structured logging also require review before production use.
- Never store tokens in source files, README text, logs, issues or commits.

## Tests and status

- Source inspection: **PASS** for identifying the current code paths.
- Automated tests: **NOT TESTED**.
- Gemini, Facebook and Blogger integration: **NOT TESTED / NOT VERIFIED**.
- Live publishing: **NOT VERIFIED**.
- Production readiness: **NOT VERIFIED**.

## GitOps and Owner approval

Use a feature branch and a focused Pull Request for changes. Record the exact test commands and results. The Owner reviews and merges. Separate Owner authorization is required before live publishing, production credentials, paid services, account changes or deployment.

## Six-Hub README Image Gallery

Each image is the official visual asset used by that hub's own README. Select an image to open the corresponding repository README. These are README artwork previews, not full-page screenshots or proof of a technical integration.

<div align="center">
<table>
<tr>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/TheRules/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/TheRules/main/assets/brand/trtt-voyage-the-rules-banner.svg" alt="TheRules — Governance README" width="180"></a><br><sub>GOVERNANCE · TheRules</sub></td>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/assets/brand/hub-identities/01-sovereign-ai-os.svg" alt="DR-DK Sovereign AI OS — Factory README" width="180"></a><br><sub>FACTORY · DR-DK SOVEREIGN AI OS</sub></td>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/assets/brand/hub-identities/02-clientflow.svg" alt="TRTT ClientFlow — CRM Product README" width="180"></a><br><sub>CRM PRODUCT · TRTT-CLIENTFLOW</sub></td>
</tr>
<tr>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/assets/brand/hub-identities/03-publishing.svg" alt="TRTT Voyage Publishing — Publishing README" width="180"></a><br><sub>PUBLISHING · TRTT Voyage Publishing</sub></td>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/assets/brand/hub-identities/04-blogger-theme.svg" alt="Blogger Theme Design Center — Presentation README" width="180"></a><br><sub>BLOGGER THEME · DESIGN CENTER</sub></td>
<td align="center"><a href="https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/blob/main/README.md"><img src="https://raw.githubusercontent.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/main/assets/brand/hub-identities/05-github-seo-spider-web.svg" alt="GitHub SEO Spider Web — Discovery README" width="180"></a><br><sub>DISCOVERY · GITHUB SEO SPIDER WEB</sub></td>
</tr>
</table>
</div>

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

---

## Public Spider Web Connection

This repository is listed in the [TRTT Voyage public Spider Web directory](https://trtt-voyage.github.io/TRTT-Voyage-Publishing-Website/spider-web.html) as a news automation project workspace.

- **Relationship:** Public portfolio discovery and navigation only.
- **Technical dependency:** false.
- **Canonical public registry:** [public-spider-web-graph.json](https://github.com/TRTT-VOYAGE/TheRules/blob/main/registry/public-spider-web-graph.json).

This directory link does not assert a runtime, API, package, shared-data, deployment, or automated workflow integration. Implementation, external validation, production readiness, indexing, and search ranking are not established by this listing. This repository retains its own source history, purpose, licence, and technical boundaries.
