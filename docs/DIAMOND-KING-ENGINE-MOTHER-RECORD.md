# DIAMOND KING ENGINE — Repository Mother Record

**Repository:** `TRTT-VOYAGE/news-automation`  
**Record type:** Canonical repository Mother PR record  
**Portfolio role:** RSS-to-Bengali editorial transformation and optional social/blog publishing prototype  
**Record status:** `PROPOSED` until this PR is reviewed and merged  
**Last source inspection:** 2026-12-23

## 1. Canonical identity and integration boundary

This repository remains the source of truth for its own implementation, dependencies, configuration, tests and publishing behavior. The DIAMOND KING ENGINE should reference this record and the repository's canonical files; it must not copy the repository source tree into a central repository.

- Public repository: `https://github.com/TRTT-VOYAGE/news-automation`
- Default branch observed: `main`
- Spider Web relationship: public discovery/navigation only, as described in the repository README.
- Runtime dependency on another TRTT repository: **NOT ESTABLISHED**.
- External services referenced by source: RSS.app feed, Google Gemini, Facebook Graph API, Blogger API.
- Credentials and tokens: must remain in approved secret stores; never mirror them into the Engine.

## 2. Source-backed implementation inventory

The following observations come from reading `main.py`, `publishing_safety.py` and `README.md` on `main`:

| Area | Observed behavior | Evidence status |
|---|---|---|
| RSS ingestion | Parses a hard-coded RSS URL and selects the first entry | Source inspected |
| Editorial transformation | Sends title and summary to a Gemini model for Bengali rewriting | Source inspected; live model call NOT TESTED |
| Source URL validation | Accepts absolute HTTP(S) URLs and rejects embedded credentials | Source inspected; automated tests NOT RUN |
| Blogger HTML rendering | Escapes generated text and validates/escapes the source URL before rendering | Source inspected; automated tests NOT RUN |
| Facebook publishing | Posts to a configured Page when both Page ID and token are present | Source inspected; API behavior NOT VERIFIED |
| Blogger publishing | Sends a post request when blog ID and token are present; checks HTTP response status | Source inspected; API behavior NOT VERIFIED |
| Editorial approval | No separate human approval gate is visible before configured publishing calls | Source inspected; risk requiring remediation |
| Dependencies | Imports include `feedparser`, `google-generativeai`, and `requests`; no dependency manifest was found at inspected root paths | NOT PINNED / NOT VERIFIED |
| Automated tests | No test file was found at the inspected conventional path | NOT TESTED |

This inventory is deliberately limited to inspected source paths. It is not proof that every repository file or workflow has been exhaustively audited.

## 3. Safety and production-readiness gaps

1. **Human editorial gate:** introduce a review/approval boundary before any public post. A successful AI rewrite is not fact-checking, originality verification, legal review or publication approval.
2. **Source attribution:** preserve and display source title, URL, publisher and publication date where available; verify copyright and image rights before publishing.
3. **Configuration:** move the RSS URL and model identifier into validated configuration; reject missing or malformed required settings before work begins.
4. **Dependency reproducibility:** add a maintained, pinned dependency manifest and document a supported Python version.
5. **Failure handling:** standardize timeout, HTTP error, retry, rate-limit and partial-publication behavior. Avoid printing tokens or sensitive provider responses.
6. **Idempotency:** add a stable source-item key and durable duplicate-publication protection before enabling scheduled or repeated execution.
7. **Observability:** record safe structured outcomes (source identifier, destination, status and timestamp) without secrets or unnecessary personal data.
8. **Tests:** add isolated tests for malformed RSS entries, unsafe URLs, HTML escaping, provider failures, missing configuration, duplicate items and approval denial.

## 4. Engine registry contract

The Engine may register only the following source-backed metadata:

- repository identity and visibility;
- this canonical Mother PR URL and lifecycle state;
- links to `main.py`, `publishing_safety.py`, and this record;
- declared external-service interfaces (RSS, Gemini, Facebook, Blogger);
- dependency and risk notes;
- verified test/check evidence with commit SHA and timestamp.

The Engine must not infer that a provider is connected, credentials exist, publishing is enabled, or production is healthy from source code or configuration variable names alone.

## 5. Mother PR acceptance and lifecycle

This is the repository's proposed canonical Mother PR. Before it can be marked accepted:

- verify this record against the current default branch and repository rules;
- review all changed files and confirm no secrets or private data were introduced;
- run appropriate documentation/link checks if configured;
- record exact-head CI results, or state `NOT TESTED` when no relevant check exists;
- obtain the repository-required Owner review and merge;
- after merge, read back the record from the default branch and update the Engine registry using the actual merge commit.

Do not create another Mother PR for this repository if this one is accepted. Later implementation work must be separate, scoped Child PRs with explicit dependencies and evidence.

## 6. Status vocabulary

- `PASS`: directly verified by recorded evidence.
- `FAIL`: a check ran and failed.
- `NOT TESTED`: no test was run.
- `NOT VERIFIED`: evidence is insufficient to confirm the claim.
- `BLOCKED`: a documented dependency or permission prevents progress.
- `WAITING FOR OWNER`: repository governance requires Owner review or merge.

## 7. Current truthful status

- Repository identity and public README: **PASS — inspected**.
- Source-path inventory: **PASS — limited inspection**.
- External provider connectivity: **NOT VERIFIED**.
- Automated tests: **NOT TESTED**.
- Human editorial approval gate: **NOT IMPLEMENTED in inspected execution path**.
- Production readiness: **NOT VERIFIED**.
- Mother PR acceptance: **WAITING FOR OWNER REVIEW AND MERGE**.

**Owner authority:** The repository README states that the Owner reviews and merges. This PR does not merge itself, enable live publishing, or authorize production credentials.
