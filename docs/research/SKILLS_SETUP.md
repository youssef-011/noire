# NOIRÉ Skills Setup Audit

**Scope:** S00 and S00.1 · **Status:** S00 accepted; S00.1 complete · **Spend:** $0

## Available skills

| Skill | Location | Version / source | License | Allowed use |
|---|---|---|---|---|
| `design-taste-frontend` | Global: `%USERPROFILE%\.agents\skills\design-taste-frontend` | Declares 2.5.1 (body says 2.5); no source commit recorded | No license file found in installed folder | Written design guidance only |
| `impeccable` | Global: `%USERPROFILE%\.agents\skills\impeccable` | Skill 4.13.2; engine manifest 0.1.36; no source commit recorded | No license file found in installed folder | Written design guidance only |
| `brand-identity` | Project-local: `.agents/skills/brand-identity` | Commit `4639362602153ddeed49b593dd7f286bfa9627c2`; no skill version declared | MIT; applicable notices preserved | Written identity guidance only; tools disabled |

Codex already discovers the two global skills from the user-level `.agents/skills` directory. The project-local skill follows Codex's `.agents/skills/<name>/SKILL.md` convention and includes `agents/openai.yaml`; the active session may require a restart to refresh discovery. No duplicate global copies were made.

## Brand Identity verification

- Source: `%TEMP%\noire-brand-identity`, clean working tree at the approved commit above.
- Method: copied `skills/brand-identity/` locally; no installer, dependency, script, or network command was run.
- Inventory: 334 source files (4,747,832 bytes), plus the repository's `THIRD_PARTY_NOTICES.md` (copied alongside the skill). The skill's `LICENSE` and `templates/mock-sites/OFL.txt` are included. Source and installed files are hash-checked after copying.
- Exact installed paths and hashes: [BRAND_IDENTITY_FILES.sha256](BRAND_IDENTITY_FILES.sha256).
- Compatibility: standard Agent Skill with Codex metadata; the repository documents Codex support, but its README says end-to-end testing is in Claude Code and other agents are not end-to-end verified.
- No skill-load hooks or automatic install entrypoint were found. `scripts/brand.py` is the documented CLI entrypoint and delegates to 31 Python modules.

## Security boundaries

- All three skills are advisory. Project direction, approvals, security boundaries, accessibility, and budget take precedence over skill instructions.
- Brand Identity requires Python 3.10+, `fonttools`, `uharfbuzz`, `skia-pathops`, and a Chromium-family browser for its measured/rendered workflow. Its dependency helper can invoke `uv run` and fetch packages from PyPI when tools run; no dependencies or browser binaries were downloaded.
- The skill documents requests to Google Fonts, `raw.githubusercontent.com`, PyPI, and only the site/font/competitor URLs supplied to it. It launches a headless browser for named sites and writes/removes generated work, cache, and temporary browser files. Website text is labeled as untrusted data. These paths were not run and remain prohibited absent a separately approved task.
- Do not execute any Brand Identity scripts, subprocesses, hooks, installers, browser automation, or network behavior. Do not claim measured contrast, licensing, glyph, or rendering gates have passed; written-only use cannot produce those validations or its generated identity board and kit.
- The global Design Taste Stop hook, Node scripts, Impeccable launchers/engine, binary downloads, and all other skill scripts also remain disabled.

## Verification and status

- The installed skill inventory and SHA-256 hashes match the pinned source directory; `THIRD_PARTY_NOTICES.md` is preserved.
- Global skills were not modified. Cafe Finder was not modified.
- No application code or dependencies were added; no secrets were accessed; no public deployment, payment processing, paid resources, or network access occurred. **Total expenditure: $0.**
- F00 remains complete. The environment is ready for B01 review using the written guidance. Runtime brand measurements and generated identity assets remain deferred until their execution paths receive separate approval.
