# NCAA contract terms publication

This offline step adds reviewed settlement details to existing **Spread & Totals**
cards. It operates after a verified owner return and before rendering the public
projection. It does not run the owner, fetch provider data, fit a model, select a
side or publish a site. NCAA men and women retain separate identities.

The current board has no qualified contract positions. No real populated-card
join or new model forecast is claimed by these implementation tests.

## Inputs and exact match

The owner projection uses `sel.ncaa.r58.all_game_cards.v1`. Its original public
contract projection retains the proposition, YES/NO labels, strike, operator,
orientation and observation clock, but omits settlement rules and their source
hashes. The B153 review ledger uses
`sel.ncaa.r51.native_terms_review_ledger.v1`; each reviewed record contains the
normalized contract and a byte-count/SHA-256 reference to
`sel.ncaa.r51.reviewed_native_binary_terms.v1`.

`enrich_contract_terms.py` requires the expected input hashes from the independently
verified owner return. Merely calculating a hash for an arbitrary file does not
authenticate that file as an owner result. The tool verifies those exact bytes,
each joined terms JSON, and the official PDF against both the review and ledger
pins. It uses local artifacts only. The exact pinned PDFs and their actual
retrieval clocks remain evidence; the tool does not assume that a current PDF was
available before a historical game.

Every match must agree on contract ID, league, game ID, target, event time,
metadata observation time, literal proposition and side labels, literal strike,
strict or inclusive operator, and score orientation. Equivalent timezone offsets
denote the same instant. The proposition, labels and strike spelling are not
rewritten. The position must also agree with its containing game and saved
season. Original metadata hashes, reviewed rule fields and native-reverification
proof must agree between the ledger and referenced terms.

There is no latest-record, nearest-time, team-name-substring or half-point
fallback. A contract rebound to another game or target is rejected. Different
witnesses at one observation clock remain ambiguous because the public B171 row
does not identify which omitted metadata hash priced the side. Identical duplicate
records may collapse to one witness. Missing, unverified or conflicting joins keep
the original position and add an explicit unavailable reason. Invalid binary
probabilities, half credit or a selection other than YES/NO stop the operation.

## Publication fields

Only this added `contract_terms` object is eligible for rendering:

| Field group | Public content |
|---|---|
| Settlement | Period, explicit overtime policy, postponement rule, void/exception rule and settlement scope |
| Native source | Kalshi name, original metadata observation clock, metadata hash and exact contract hash |
| Reviewed terms | Verified byte count and SHA-256 |
| Official terms | Observed allowlisted Kalshi PDF URL, actual retrieval clock, byte count and SHA-256 |
| Review | Review schema/parser, ledger hash and exact reviewed-record hash |
| Qualifications | Original period basis, normal-resolution limitation, fair-price exception and no inferred historical availability/rights |

Private artifact paths, raw native response bodies, credentials, order books and
unknown extension fields are not exported. The reviewed source schema has no
native market-page URL, so none is invented. The actual observed official PDF URL
is retained. A fair-price exception is not relabeled as binary NO. The existing
forecast, price and source clocks stay separate.

The details panel shows rules and full source hashes. PNG/SVG cards show the
verified full-game/overtime scope when supplied, refer to the board for full
rules, and retain the corresponding public hashes in SVG metadata. The renderer
does not turn unavailable terms into default settlement conventions.

## Run after the next verified owner return

The variables below denote existing, verified local artifacts and hashes; this
is a publication command, not the owner research launch. The artifacts root is
the extracted return root containing the relative `terms_reference.path` files.
The official-terms root contains the already-verified `BASKETBALLSPREADS.pdf` and
`BASKETBALLTOTALS.pdf` assets. Do not fetch replacements silently. The original
native HTML must contain exactly the same JSON projection as the input JSON.

```bash
python3 -m examples.ncaa_review.enrich_contract_terms \
  --input-json "$OWNER_PUBLIC_CARDS_JSON" \
  --input-sha256 "$OWNER_PUBLIC_CARDS_SHA256" \
  --terms-ledger "$OWNER_B153_TERMS_LEDGER" \
  --terms-ledger-sha256 "$OWNER_B153_TERMS_LEDGER_SHA256" \
  --artifacts-root "$VERIFIED_RETURN_ROOT" \
  --official-terms-root "$VERIFIED_OFFICIAL_TERMS_ROOT" \
  --input-native-html "$OWNER_NATIVE_CARDS_HTML" \
  --input-native-html-sha256 "$OWNER_NATIVE_CARDS_HTML_SHA256" \
  --output-folder "$NEW_TERMS_REVIEW_FOLDER"

python3 -m examples.ncaa_review.render_owner_share_cards \
  --input-native-html "$NEW_TERMS_REVIEW_FOLDER/native.enriched.html" \
  --output-folder "$NEW_PRESENTATION_FOLDER"
```

The enrichment folder must be new. It receives `share_cards.enriched.json`, optional
`native.enriched.html`, and `contract_terms_enrichment_report.json` with input and
output pins, each join decision, unavailable reasons and zero fit/forecast/network
counts. The original files remain intact. The existing rendering bridge copies
the public presentation asset. Source publication and hosted deployment require
their own receipts; neither command performs either action.

Material tests cover both leagues and targets, every identity component,
same-clock ambiguity, rebinding, missing and altered artifacts, changed rules,
private fields, unsafe local paths, binary probability integrity and unchanged
integer-equality NO outcomes. All populated test inputs are explicitly invented.
