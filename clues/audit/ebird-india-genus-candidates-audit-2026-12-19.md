# eBird India genus candidate audit — 19 December 2026

## Scope
A first-pass geographic audit of the four eBird/Clements genus candidate batches, using the uploaded eBird Taxonomy v2026 CSV and Clements v2026 checklist CSV. The Clements range descriptions were checked to distinguish India-region records from matches caused only by the phrase "Indian Ocean" or distributions outside the intended India-region scope.

This is a **partial audit**, not final editorial approval. The remaining candidates still require row-by-row validation of species code, common name, scientific name, family, genus answer, clue wording, and appropriate difficulty. A Clements range phrase is not by itself proof of national occurrence in India.

## Results
- Candidate records originally in four batches: 168
- Excluded after this geographic pass: 10
- Remaining drafts requiring full validation: 158
- Approved, verified clue bank (separate file): 30
- Approved total toward the 1,500 target: 30

## Excluded records
These records remain in their original batch files for traceability, but are marked `editorial_status: "excluded"` and `verified: false`. They must not be used for puzzle generation.

| ID | Species | Reason |
|---|---|---|
| BBEBIRDGEN113 | Red Fody | Clements range describes Madagascar and introduced Indian Ocean islands; no India-region occurrence established. |
| BBEBIRDGEN116 | Zebra Dove | Clements range describes Southeast Asia and western Indian Ocean islands; no India-region occurrence established. |
| BBEBIRDGEN127 | Black Noddy | Oceanic range reference to the northeastern Indian Ocean does not establish India-region occurrence. |
| BBEBIRDGEN146 | Fulmar Prion | Clements range is Heard Island and outlying New Zealand islands; southern Indian Ocean wording is not India occurrence. |
| BBEBIRDGEN153 | Lark Sparrow | Clements range is in North America; no India-region occurrence. |
| BBEBIRDGEN195 | Barau's Petrel | Clements range is Réunion and tropical Indian Ocean; no India-region occurrence established. |
| BBEBIRDGEN197 | Abbott's Booby | Clements range refers to Christmas Island, Seychelles/Mascarenes and oceanic waters; no India-region occurrence established. |
| BBEBIRDGEN219 | Sooty Albatross | Clements range is South Atlantic and southern Indian Ocean islands/waters; no India-region occurrence. |
| BBEBIRDGEN220 | Bulwer's Petrel | Clements range is oceanic/island distribution; no India-region occurrence established by the range description. |
| BBEBIRDGEN247 | Macaroni Penguin | Clements range is subantarctic South Atlantic and southern Indian Ocean islands; no India-region occurrence. |

## Next validation gate
For each of the 158 remaining draft records:
1. Match `species_code` to an extant eBird taxonomy species row.
2. Confirm the common name, scientific name, family, and genus against that row.
3. Review the Clements range description for a defensible India-region occurrence; do not count "Indian Ocean" alone.
4. Check that the genus answer is correct and the clue is unambiguous, self-contained, and not answer-revealing.
5. Assign difficulty based on clue knowledge and answer/crossword suitability, not genus length alone.
6. Keep `verified: false` and `editorial_status: "draft"` until editorial review is complete.

No approved clues were added by this audit.
