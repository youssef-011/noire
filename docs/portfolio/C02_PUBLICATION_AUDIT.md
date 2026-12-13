# C02 publication audit — 2026-12-14

## Decision
Publication clearance is blocked. C01.1 presentation and Portfolio Edition scope are owner-approved. This approval does not grant redistribution rights. No push, PR, tag, release or deployment is performed in C02 while this issue remains unresolved.

The audit found docs/design/prototype/images/home/noire-home-hero-16x9.jpg tracked since commit a90d909 (blob 14fd97661b0375f9ab69b598e2f6b177aefafece). The local file is preserved and removed only from the candidate Git index. Existing history still contains it; a read-only GitHub contents query confirmed the identical blob on remote main. A deletion commit cannot remove historical distribution. Obtain explicit evidence/approval covering that image, or separately approve a history/publication remediation plan; no history rewrite was attempted.

## Ownership and third-party inventory
No root LICENSE or blanket redistribution grant exists. No new source license is added; future owner commercial licensing options remain open. Public visibility does not itself establish an open-source license. Project-owned SVG concepts, text technology symbols and the typography-only social-preview SVG contain no embedded photography. C01 screenshot/GIF/PNG derivatives and review ZIPs stay outside Git.

| Material | Local notice inspected | Publication boundary |
|---|---|---|
| Django 5.2.20 | BSD-3-Clause; bundled Python and vendor notices also present | Package installed separately; preserve all bundled notices if distributing it |
| asgiref 3.13.0 | BSD-3-Clause | Retain package notice on redistribution |
| sqlparse 0.6.1 | BSD-3-Clause in LICENSE | Retain copyright, conditions and disclaimer |
| tzdata 2026.6 | Apache-2.0, bundled license files | Preserve applicable license/notice obligations |
| ty 1.4.0 | MIT | Development tool; preserve notice if bundled |
| Cormorant Garamond / Manrope | Paired SIL OFL 1.1 notices remain local; pinned provenance in font inventory | No font binaries/notices added to Git; any future font bundle must preserve its notices and terms |
| AI photography / screenshots / GIFs | Local-use approval; redistribution not verified | Excluded from candidate; legacy hero in history blocks clearance |
| Installed design skills | Audit/inventory retained; installations excluded | No skill code bundled or executed |

This inventory records observed licenses, not a new license for NOIRÉ. Trademark/domain clearance, AI image provenance terms and commercial-use rights remain unresolved. Dependency binaries and font assets are not part of the candidate source package.

## Verification
- Existing 41-test suite passed in 17.667 seconds using a disposable database.
- Django checks, migrations, migration drift check, repeatable 3/12/24 seeding passed.
- Scoped ty domain check and pip check passed; five locked wheel hashes and 4,364 installed RECORD hashes matched.
- Initial tracked inventory: 223 files, including the legacy hero. Candidate after untracking: 222 existing files, with no other restricted binary/database/credential/environment/skill-installation paths. New C02 documents are separately reviewed before commit.
- Removed a local administrator alias from the historical Q02 narrative without changing its test result. Scoped token/private-key/embedded-raster pattern scan found no matches. Repository inventory and changes reviewed; this is not a guarantee that arbitrary secrets can be detected.
- Before/after SHA-256 comparison preserved all 103 operational database, photography, derivative and font files. Database SHA-256: 1e3d17375ecaf8ee16160b1ed46bc1ba544d439a929cacd6abf284a6d5bc6f9e.
- No production database connection was used for migrations/tests. Local evidence is under D:/NOIRE/reviews/C02.
- 57 documentation references resolved; git diff --check passed; ignore checks passed for environment secrets, private prompts, skill installations, databases, GIFs and the preserved hero. Fresh dependency downloads were not repeated; local setup migration/seeding steps were exercised with installed hash-verified packages.
- GitHub workflow inventory returned zero workflows. [CI proposal](CI_PROPOSAL.md) is disabled documentation, not a successful hosted run.

## Release gates
- [x] C01.1 visual presentation and Portfolio Edition preparation approved.
- [ ] Resolve historical hero redistribution and all intended media publication rights.
- [ ] Review final source diff and authorize publication clearance; then push cleared branch and open draft PR.
- [ ] Review and pin CI actions; validate synthetic-data workflow on a clean hosted runner within free usage.
- [ ] Final release approval and approved commit/tag selection. Do not merge or create v1.0.0 yet.
- [ ] Preserve exact-320, measured CLS, screen-reader/device and production hardening limitations. A portfolio release does not satisfy these gates.

Spend: $0. No new dependencies or source license.

## C02.2 owner review and resolution — 2026-12-14

The owner reports a personal visual review found no apparent third-party brand or artwork similarities and wishes to proceed with Portfolio Edition. This is recorded as the owner's visual assessment, not verified legal clearance or proof of the generation inputs.

The focused C02.1 investigation traced the JPEG to the supplied standalone clipboard PNG (SHA-256 f068d80001985cf4672a10f6a1a8532b239ab0eae116609d513142e414347ee4). The PNG contains only IHDR/IDAT/IEND chunks, with no provider metadata. Its original generation conversation, generating account/service and input-image permissions remain unestablished. The OpenAI metadata documented for the separate Nocturne portrait does not establish this hero's provenance.

The [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/) assign OpenAI's output rights to the user to the extent allowed by law, require rights to inputs, and exclude third-party output from that assignment. They cannot establish that this particular file was generated by the owner using that service. The [sharing policy](https://openai.com/policies/sharing-publication-policy/) requires review, attribution and clear AI disclosure; visual review satisfies only part of that process. No infringement is established by this audit, but affirmative redistribution clearance remains unresolved under the owner's publication condition.

Shortest resolution: obtain the owner's asset-specific confirmation of who generated the hero, the provider/account context and whether any uploaded reference material was used and authorized; retain the original generation record/output where available. Review that evidence against the applicable terms and record explicit permission for public redistribution. This route preserves the existing repository and its history.

If provenance cannot be established, the no-history-rewrite fallback requires separate approval: prepare a source-only export/new independent repository from the cleared current tree, excluding Git ancestry and uncleared media. Preserve the original history and assets; separately seek approval to restrict the old repository's visibility. This does not retract existing public copies or itself clear historical rights. No new repository, visibility change, push, PR, release or license was created. The existing branch remains local pending resolution.
