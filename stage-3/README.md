# Stage 3 — Ordo access, keywords, and source-data capture

## What is committed

- `ordo_keywords_and_access_ledger.json` is the durable structured ledger for every Ordo/path-specific Auxiliary, unique Follower, and unique equipment item that can be verified from the currently available project notes.
- It records the known EP costs for all Ordo-specific equipment.
- It records the known names and exact Ordo/path access for six unique Followers and four Auxiliaries.
- It defines fail-closed validation: an Ordo-restricted option is rejected unless explicitly allowed for the selected Ordo/path; missing operative keyword data blocks validation; Pariah adds +1 to each non-MACHINE Follower's base Follower Capacity cost.
- It keeps the three resource systems separate: Retinue Follower Capacity, per-operative Wargear Capacity, and Retinue-wide Equipment Points.

## Important completeness warning

This is **not yet the complete Followers or equipment catalogue**. The full Player Rules and Equipment PDFs were uploaded earlier in the conversation, but their page-level contents are not present in the current working context and are not stored in the repository. I will not invent profiles, keywords, follower capacity costs, default wargear, creation choices, abilities, equipment effects, EP costs, or eligibility restrictions.

The ledger marks missing source fields as `null` and entries as `access_known_data_incomplete`. These are intentionally not recruitable records.

## Required source handoff to complete the transcription

Please attach the two source PDFs again in this chat:

1. `Acolyte 2 Player Rules.pdf`
2. `Equipment rules.pdf`

I can then transcribe every common and Ordo-unique Follower, Auxiliary, and equipment option into versioned JSON data with source page references, then generate the actual New Recruit catalogue entries and restrictions from that data.

## Keywords and restriction implementation contract

- Every operative needs its complete source-defined keyword list.
- Keywords are stable IDs, stored separately from display names.
- No keyword is inferred from a name or faction.
- `MACHINE` is the only keyword confirmed by the current transcription.
- Pariah's surcharge is calculated from the actual keyword list and does not overwrite the source/base capacity cost.
- Ordo/path access is evaluated before an option can be selected and again during roster validation.
- Auxiliaries remain scenario-level assets, cannot level up, and cannot change default wargear.
- An entry with unknown keywords or incomplete source data must fail release validation rather than silently pass.

## New Recruit status

The existing `.gst` and `.cat` are still a prototype. The ledger is structured source data, not a claim that all restrictions are already enforced in the Builder. New Recruit supports homebrew systems built from a game-system file and catalogue files, and its own Builder should be used to test each published update. See the [official homebrew tutorial](https://www.newrecruit.eu/tutorials/homebrew).
