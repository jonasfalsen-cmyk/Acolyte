# Acolyte Retinue Creator — campaign prototype

A standalone browser-based Acolyte V3 roster and campaign companion. It is designed to work alongside the New Recruit catalogue in this repository.

## Run locally

From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/creator/`. Serve over HTTP so the page can load the optional provisional catalogue JSON. The creator still supports custom Follower entries if that reference file is unavailable.

## Current prototype features

- Create and name a Retinue; choose Ordo, Puritan/Radical path and one of the six backgrounds.
- Recruit persistent Follower instances from the provisional list or add custom Followers for later source transcription.
- Track each operative's name, Level, XP, advancement notes, Follower Capacity cost, keywords, individual Wargear Capacity and assigned wargear.
- Add custom wargear and record its actual Wargear Capacity cost separately from provisional reference WP.
- Add Retinue-wide equipment and record its actual EP cost; track shared EP allowance and spend separately from individual Wargear Capacity.
- Record games, outcomes, dates and XP awards for the Acolyte and each Follower. Leader level updates from the known XP thresholds; each Follower has a persistent XP total, editable level and advancement notes because follower advancement thresholds/effects still need source transcription.
- Apply known automatic leader milestones: Follower Capacity and Wargear Capacity at levels 4/8/12/16/20, +1 W at 6/14, +1 M at 10 and +1 APL at 20.
- Record the chosen BS/WS increases and advancement notes for Battle Honours and ploys. Choices with random or user-selected outcomes remain editable rather than invented.
- Autosave in the current browser, export a portable campaign JSON backup, and load a previous JSON save.

## New Recruit use

The `.gst` and `.cat` files are at the repository root. In New Recruit Builder try **Add more games → Add from Github**, enter `jonasfalsen-cmyk/Acolyte`, and select the `stage-1-foundation` branch / latest changes. If the private repository is not visible, use the official [New Recruit homebrew tutorial](https://www.newrecruit.eu/tutorials/homebrew) and the Data Editor GitHub-token import workflow. The repository contains source PDFs, so do not make it public merely to simplify import; if private-repository access is not supported, create a separate data-only repository first. The catalogue supplies the New Recruit force/selection workflow and profile fields. This browser companion supplies campaign progression, persistent roster notes and resource tracking that are not currently encoded as a New Recruit roster export.

The campaign JSON is **not** a New Recruit `.ros`/roster file. Use New Recruit to create and manage the in-game roster; keep the JSON save as the campaign record. A direct, round-trip conversion between the two formats remains future integration work and is not claimed as complete.

## Data and rules boundaries

- This is a working draft manager, not a fully rules-validating engine.
- The eight imported Follower profiles and equipment index are temporary reference data. They are visibly marked provisional. Stats, keywords, eligibility, WP/EP and equipment effects must be reconciled against the user's Acolyte V3 PDFs.
- The user's explicit access matrix is applied to Gyrinx (Xenos Radical). Unknown Follower classifications remain unclassified/draft-only; the creator does not infer that an unknown Follower is Common.
- A Follower explicitly designated Common by the source rules is globally available to all three Ordos and both paths. Add or classify further entries only when the source confirms them.
- Follower Capacity is shared Retinue-wide. Wargear Capacity is individual to each operative. EP is shared Retinue-wide. Provisional reference WP and EP are displayed separately and are never silently substituted for actual costs or limits.
- Follower Capacity costs, follower Wargear Capacity values and actual equipment costs can be entered manually when known. Blank means unknown, not zero.
- Pariah surcharge, complete Ordo equipment eligibility, Auxiliary restrictions, campaign injury/death/retirement rules, follower advancement and full legality validation are not yet implemented.
- Leader XP thresholds and listed level milestones are implemented from the user's transcribed rules. BS/WS choices and Battle Honours/ploy selections are recorded by the player; the app does not invent the result of random rolls or choice effects. Follower XP is tracked per operative, but their level and advancement choices remain manual until the follower progression rules are transcribed.

## Validation

Run:

```bash
python -m unittest discover -s tests -v
```

Structural tests verify XML well-formedness, IDs, game-system/profile references, selection groups and their links. These tests do not replace a real import check in New Recruit Builder. No successful in-app import is claimed until it has been performed.
