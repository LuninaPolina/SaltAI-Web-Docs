# RxNorm Approximate Match

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Finds approximate (fuzzy) RxNorm matches for a given term. Useful when the exact spelling or full drug name is uncertain. Returns a JSON-formatted string of results and a status message.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxNormApproximateMatch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to resolve user-entered or noisy drug terms to likely RxNorm concepts before doing precise lookups. Typical flow: provide a drug term (e.g., misspelled or partial name), review the returned candidates, then pass selected identifiers to downstream nodes for detailed info or relationships.

## Inputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">term</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The drug or clinical term to search with approximate/fuzzy matching in RxNorm.</td><td style="word-wrap: break-word;">acetominophen</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">approximate_matches</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string containing the search term and the approximate match results as returned by RxNorm.</td><td style="word-wrap: break-word;">{   "search_term": "acetominophen",   "results": { "approximateGroup": { "candidate": [ {"rxcui": "161", "name": "Acetaminophen", "rank": "1"} ] } } }</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status describing success or the error encountered.</td><td style="word-wrap: break-word;">Successfully retrieved approximate matches for 'acetominophen'</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Input term must not be empty; otherwise an error status is returned.
- approximate_matches is a pretty-printed JSON string; parse it before programmatic use.
- Results reflect RxNorm approximate matching and may include multiple candidates with ranks/scores; manual selection may be required.
- Network or API issues will be returned as an error message in the status and/or within the JSON payload.
- This node does not filter to active ingredients only; it returns whatever the RxNorm approximate match endpoint provides.

## Troubleshooting
- Empty input term: Provide a non-blank term to avoid 'Error: Term cannot be empty'.
- API error in results: Inspect the status and the JSON payload for an 'error' field; retry later or validate the term formatting.
- No candidates returned: Try a broader or alternative spelling; remove dosage forms or strengths to broaden matching.
- Parsing issues downstream: Ensure you parse the JSON string output before accessing fields like candidate lists.
- Slow or rate-limited responses: If results are intermittent, reduce request frequency or retry after a short delay.
