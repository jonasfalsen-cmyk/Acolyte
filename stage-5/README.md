# Stage 5 — Roster builder logic

## Purpose

Stage 5 translates the Stage 1–4 rules model into deterministic builder behavior. It remains a custom Acolyte V3 system; it does not use Kill Team 2021 rules.

## Important Follower access rule

**Every Follower that is not explicitly Ordo-specific is a common Follower and is available to all three Ordos (Malleus, Xenos, Hereticus) and both paths (Puritan and Radical).**

The builder must therefore maintain two distinct Follower pools:

- **Common Followers:** available to every Ordo/path. They do not need an entry in the Ordo-specific access matrix.
- **Ordo-specific Followers:** only those explicitly identified as Ordo-specific by the source rules. These require an explicit allow record for the selected Ordo/path. Excluded or unknown access fails closed.

A missing entry in the Ordo-specific matrix must never be interpreted as excluding a common Follower. Conversely, an unclassified Follower must not silently be treated as common; its source classification must be resolved before rules validation.

Common access does not exempt a Follower from other rules. Capacity, Pariah surcharge, keywords, creation choices, default wargear, individual Wargear Capacity, and any source-defined eligibility still apply.

## Files

- `roster_builder_logic.json` — selection workflow, Follower access classification, resource ledgers, validation states, and fail-closed behavior.
- `roster_builder_access_tests.json` — acceptance cases for all six Ordo/path combinations and core resource/access invariants.
- `roster_validation_cases.json` — explicit expected outcomes for common-Follower access across Ordos, unresolved classifications, Pariah surcharge, resource separation, leader cardinality, and auxiliary restrictions.

## Executable checks

Run `python -m unittest discover -s tests -v` from the repository root to execute the follower-access contract tests in `tests/test_follower_access.py` and the New Recruit XML structure checks in `tests/test_catalogue_xml.py`. The tests cover all six Ordo/path combinations for common Followers, explicit Ordo-specific access, unresolved classifications, Pariah capacity surcharge, Auxiliary separation, and independent Wargear Capacity/EP accounting.

## Resource separation

- Follower Capacity is a Retinue-wide pool for persistent Followers.
- Wargear Capacity is individual to each operative.
- EP is a separate Retinue-wide pool.
- Auxiliaries are scenario assets, not persistent Followers, and do not gain campaign XP.

## Current limitations

The PDFs are stored in `source-pdfs/`, but their text has not yet been extracted in this workflow. The common-Follower availability rule is confirmed, but the complete common-Follower catalogue and its source-defined profiles, keywords, costs, default wargear, creation choices, and abilities remain pending. The same applies to the complete equipment catalogue, EP allowance, and other source-dependent details.

Draft roster creation can proceed with placeholders. Rules validation and release readiness remain blocked until mandatory source data is complete and the New Recruit catalogue is tested.
