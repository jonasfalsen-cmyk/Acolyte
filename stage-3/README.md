# Stage 3 — Ordo access, keywords, and source-data capture

## What is committed

- `ordo_keywords_and_access_ledger.json` is the durable structured ledger for every Ordo/path-specific Auxiliary, unique Follower, and unique equipment item that can be verified from the currently available project notes.
- It records the known EP costs for all Ordo-specific equipment.
- It records the known names and exact Ordo/path access for six unique Followers and four Auxiliaries.
- It defines fail-closed validation: common Followers are available to all Ordos and both paths; only explicitly Ordo-specific Followers require a matching allow record; missing operative keyword data blocks validation; Pariah adds +1 to each non-MACHINE Follower's base Follower Capacity cost.
- It keeps the three resource systems separate: Retinue Follower Capacity, per-operative Wargear Capacity, and Retinue-wide Equipment Points.

## Important completeness warning

This is **not yet the complete Followers or equipment catalogue**. The Player Rules and Equipment PDFs are stored in the private repository under `source-pdfs/`. The GitHub file connector can confirm and retrieve the binary files, but it does not extract their page text in this workflow. I will not invent profiles, keywords, follower capacity costs, default wargear, creation choices, abilities, equipment effects, EP costs, or eligibility restrictions.

The ledger marks missing source fields as `null` and entries as `access_known_data_incomplete`. These are intentionally not recruitable records.

## Remaining source extraction

The next source-dependent step is to extract the two PDFs' page text and transcribe every common and Ordo-specific Follower, Auxiliary, and equipment option into versioned JSON with page references. The user has no more uploads available today, so continue with the verified structural work and leave unknown game values explicitly pending until the source text can be accessed.

## Keywords and restriction implementation contract

- Every operative needs its complete source-defined keyword list.
- Keywords are stable IDs, stored separately from display names.
- No keyword is inferred from a name or faction.
- `MACHINE` is the only keyword confirmed by the current transcription.
- Pariah's surcharge is calculated from the actual keyword list and does not overwrite the source/base capacity cost.
- Every Follower record carries `access_scope`: `common`, `ordo_specific`, or `null` while unresolved.
- Common Followers are available to Malleus, Xenos, and Hereticus, Puritan and Radical; they do not need an Ordo matrix entry.
- Ordo/path access is evaluated for explicitly Ordo-specific Followers, Auxiliaries, and restricted equipment before selection and again during roster validation.
- Auxiliaries remain scenario-level assets, cannot level up, and cannot change default wargear.
- An entry with unknown keywords or incomplete source data must fail release validation rather than silently pass.

## New Recruit status

The existing `.gst` and `.cat` are still a prototype. The ledger is structured source data, not a claim that all restrictions are already enforced in the Builder. New Recruit supports homebrew systems built from a game-system file and catalogue files, and its own Builder should be used to test each published update. See the [official homebrew tutorial](https://www.newrecruit.eu/tutorials/homebrew).
