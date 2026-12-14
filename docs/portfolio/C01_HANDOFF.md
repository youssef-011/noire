> Current status: C04 authorizes the inventoried visual portfolio on owner attestations. See [C04](C04_PUBLICATION.md) and the [self-contained gallery](gallery/index.html). Earlier pending-publication entries below are historical.

# C01 portfolio handoff

Open the owner review gallery at D:/NOIRE/reviews/C01/index.html. It combines 12 preserved FINAL screenshots, two paced GIF walkthroughs, the proposed social preview, and Django-rendered Aster House homepage captures at 1440 and 390 px. The GIFs are screenshot sequences, not live recordings. The gallery and all screenshot derivatives stay outside Git pending rights approval.

The initial README, PLAN, system map, and portfolio directory were backed up to D:/NOIRE/reviews/C01-original. Application behavior, live database, and source photography were not changed.

## Evidence

The Aster House page was rendered with the real Django templates and an isolated disposable database. The settings changed the fictional store name, homepage copy, supported display/interface font choices, and semantic palette. Browser captures at 1440 and 390 px show the alternate identity and maintained navigation. It does not represent production readiness or test a separate deployment. The existing isolated settings regression checks broader white-label behavior.

The local disposable database passed Django system checks, migrations, repeatable catalogue seeding, and all 41 existing tests. The local gallery loaded its screenshots without broken files or horizontal overflow at 1440 and 390 px; the opt-in GIF playback and stop controls worked. No hosted CI run was started.

## Publication gates

Owner review of the local presentation, redistribution rights for AI-generated photography and screenshot derivatives, final accessibility/device review, and approval of release notes remain open. Captures display synthetic Q02 order references. Review them before any public use. No public change, release tag, or deployment has been made.

## C01.1 final presentation package

Open D:/NOIRE/reviews/C01.1/index.html or extract D:/NOIRE/reviews/C01.1-review.zip and open index.html. This supersedes the earlier gallery; original C01 files remain preserved. The bundle contains all referenced assets, including the social preview PNG/SVG and screenshot walkthrough GIFs. No FINAL-folder, external local directory or network dependency remains.

The concise gallery retains desktop/mobile home, discovery and inventory views. Inventory contains fictional product/SKU/stock data with no customer contact information. NOIRÉ and Aster House are compared side by side at equal width; their existing screenshots come from separate disposable datasets. Walkthroughs are explicitly labeled screenshot sequences, not live recordings.

Validation: extracted ZIP checked in Chromium at 1440 and 390 px; every referenced image decoded, no horizontal overflow or console/page errors, GIF play/stop passed. ZIP integrity and local references passed. The 1280 × 640 software-focused social preview was rendered and visually inspected. Application behavior was unchanged; application tests were not rerun for presentation-only edits.

Publication checklist:
- [x] Owner approves exact C01.1 gallery, comparison and social preview.
- [ ] Photography and screenshot derivative redistribution approved.
- [ ] Review all GIF frames for synthetic data and readable disclosures.
- [ ] Resolve remaining Q02/release acceptance gates.
- [ ] Approve release notes and final source SHA.
- [ ] Separately authorize push, merge and publication.

All screenshot-derived media stays outside Git. Spend: $0.

## Owner approval and C02 publication gate

The owner approved C01.1 presentation and Portfolio Edition preparation. The visual checklist item is complete; redistribution clearance is separate. The prior C01/C01.1 files and local media remain preserved. See [C02 publication audit](C02_PUBLICATION_AUDIT.md) for the historical tracked hero finding, verified results and remaining release gates. No imagery ZIP is cleared for upload.

C02.3 update: the owner confirms text-only ChatGPT Business hero generation and contracting-Customer authorization to publish it. The historical hero gate is resolved on attestation, not independently verified metadata. Other imagery and review ZIPs remain uncleared. The cleared source/documentation branch is authorized for push and draft PR only.
