# Acolyte Retinue Creator — browser prototype

A standalone browser-based draft creator for the custom Acolyte V3 / Acolyte Retinue rules.

## Run locally

From the repository root, start any static HTTP server, for example:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/creator/`. The page loads the provisional catalogue from `../reference/killteam_ru_acolyte_import.json`; opening the HTML directly as a `file://` URL will usually prevent that fetch.

## Current features

- Create a Retinue and name its Acolyte leader.
- Select Ordo, Puritan/Radical path, and one of the six backgrounds.
- Enter leader level and XP; the known level-based Follower Capacity and leader Wargear Capacity increments are reflected.
- Add/remove provisional Follower records from the reference import.
- Assign provisional WP wargear to the leader or an individual Follower.
- Add provisional EP equipment to the Retinue-wide list.
- Review a live draft summary and export JSON.

## Important boundaries

- This is a draft interface, not yet a release-valid rules engine.
- The eight imported Follower profiles and equipment lists are temporary reference data. Profile values, weapon rules, WP/EP costs, eligibility, and capacity values must be reconciled against the user's Acolyte source PDFs.
- Access classification is fail-closed. Gyrinx retains the already-confirmed Xenos Radical restriction. Other imported Followers with null access classification are labelled **Unclassified · draft only**; they are not silently treated as Common Followers.
- The user's rule remains authoritative: a Follower explicitly classified as common is available to all three Ordos and both paths. No imported entry is assigned common status merely because the reference site lists it generally.
- The reference site's `reference_equipment_capacity` is displayed as reference information only. It is not substituted for the user's Follower Capacity or per-operative Wargear Capacity.
- WP and EP are displayed as separate provisional totals. No final resource limits are enforced because the user's costs and allowances differ and still require source transcription.
- Pariah's surcharge cannot be calculated until each Follower's complete, source-confirmed keyword list is available.
- Leader advancement currently updates the two known capacity values only. XP thresholds, earned benefits, Battle Honours, ploys, follower progression, Ordo-specific equipment filtering, Auxiliary rules, save/load, and full validation remain future work.

## Data flow

`creator/index.html` reads the reference import at runtime. Exported roster JSON is marked `draft_provisional_reference_data` and contains an explicit `validation.rules_valid: false` marker. It must not be represented as a valid roster until the custom rules validator is implemented and all required source fields are reconciled.
