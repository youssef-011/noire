# C02 publication audit — 2026-12-14

Current publication decision: [C04](C04_PUBLICATION.md) extends owner-attested authorization to the inventoried photography and presentation derivatives. The following preserves prior audit evidence; earlier exclusion statements are historical.

## Historical decision (superseded for remaining imagery by C04)
C02.3 decision: the historical hero blocker is resolved for the candidate branch and its preserved history on the documented owner-attestation basis below. The owner confirms they are the contracting ChatGPT Business Customer and authorizes publication. Source/documentation push and a draft PR are approved. This is not independent verification of generation metadata or legal clearance. Other photography and screenshot derivatives remain uncleared and excluded. Merge, final release and deployment remain unapproved.

The audit found docs/design/prototype/images/home/noire-home-hero-16x9.jpg tracked since commit a90d909 (blob 14fd97661b0375f9ab69b598e2f6b177aefafece). The local file is preserved and removed only from the candidate Git index. Existing history still contains it; a read-only GitHub contents query confirmed the identical blob on remote main. A deletion commit cannot remove historical distribution. The later C02.3 owner attestations resolve the project publication gate for this historical image; no history rewrite was attempted.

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
| AI photography / screenshots / GIFs | Local-use approval; redistribution not verified | Excluded from candidate; historical hero gate resolved by C02.3 attestation only |
| Installed design skills | Audit/inventory retained; installations excluded | No skill code bundled or executed |

This inventory records observed licenses, not a new license for NOIRÉ. Trademark/domain clearance, rights for other AI imagery remain unresolved; historical hero provenance is owner-attested. Dependency binaries and font assets are not part of the candidate source package.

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
- [x] Resolve historical hero publication gate through C02.3 owner attestation and Customer authorization.
- [ ] Separately clear other photography and screenshot derivatives before publishing any of them.
- [x] Owner authorizes the cleared source/documentation branch and draft PR; final merge/release remains gated.
- [ ] Review and pin CI actions; validate synthetic-data workflow on a clean hosted runner within free usage.
- [ ] Final release approval and approved commit/tag selection. Do not merge or create v1.0.0 yet.
- [ ] Preserve exact-320, measured CLS, screen-reader/device and production hardening limitations. A portfolio release does not satisfy these gates.

Spend: $0. No new dependencies or source license.

## C02.2 historical assessment — superseded by C02.3

The owner reports a personal visual review found no apparent third-party brand or artwork similarities and wishes to proceed with Portfolio Edition. This is recorded as the owner's visual assessment, not verified legal clearance or proof of the generation inputs.

The focused C02.1 investigation traced the JPEG to the supplied standalone clipboard PNG (SHA-256 f068d80001985cf4672a10f6a1a8532b239ab0eae116609d513142e414347ee4). The PNG contains only IHDR/IDAT/IEND chunks, with no provider metadata. Its original generation conversation, generating account/service and input-image permissions remain unestablished. The OpenAI metadata documented for the separate Nocturne portrait does not establish this hero's provenance.

The [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/) assign OpenAI's output rights to the user to the extent allowed by law, require rights to inputs, and exclude third-party output from that assignment. They cannot establish that this particular file was generated by the owner using that service. The [sharing policy](https://openai.com/policies/sharing-publication-policy/) requires review, attribution and clear AI disclosure; visual review satisfies only part of that process. No infringement is established by this audit, but affirmative redistribution clearance remains unresolved under the owner's publication condition.

Shortest resolution: obtain the owner's asset-specific confirmation of who generated the hero, the provider/account context and whether any uploaded reference material was used and authorized; retain the original generation record/output where available. Review that evidence against the applicable terms and record explicit permission for public redistribution. This route preserves the existing repository and its history.

If provenance cannot be established, the no-history-rewrite fallback requires separate approval: prepare a source-only export/new independent repository from the cleared current tree, excluding Git ancestry and uncleared media. Preserve the original history and assets; separately seek approval to restrict the old repository's visibility. This does not retract existing public copies or itself clear historical rights. No new repository, visibility change, push, PR, release or license was created. The existing branch remains local pending resolution.

## C02.3 owner-attested provenance — 2026-12-14

The owner attests that the historical hero was generated using ChatGPT Business, exclusively from a text prompt with no uploaded reference images. The owner personally reviewed it and found no apparent third-party brand or artwork similarities. This is owner-attested provenance, not independently verified generation metadata. No personal account identifiers are recorded.

Applicable reference: [OpenAI Services Agreement](https://openai.com/policies/services-agreement/), effective January 1, 2026, reviewed December 14, 2026:
- Section 4.1 assigns OpenAI's output rights to the contracting Customer, to the extent permitted by law.
- Section 4.3 makes the Customer responsible for input permissions, output use and suitability review.
- Section 4.4 warns that outputs may not be unique and excludes other users' requested outputs from Customer's Output.
These provisions do not independently verify this image's origin, guarantee non-infringement or confer exclusive copyright beyond applicable law. This is a publication decision on documented owner attestations, not a legal opinion or a repository license.

The owner explicitly confirms they are the contracting Customer and authorizes public publication of this output in the NOIRÉ repository. Together with the text-only generation and visual-review attestations, this satisfies the project's historical hero publication gate. No underlying generation record or account metadata was independently verified. Other product/campaign imagery, screenshots, GIFs and screenshot-derived previews remain uncleared and outside Git. The historical hero stays excluded from the candidate tree; its historical commits and local file are preserved.
