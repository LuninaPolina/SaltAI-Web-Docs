# DailyMed: Drug Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Searches the U.S. DailyMed database for prescription and over-the-counter drug information. Supports searching by NDC, drug name, SPL set ID, or active ingredient, returning both raw JSON and a human-readable summary. Handles empty results gracefully and provides basic error messaging.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/DailyMedAPINode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to retrieve drug label/product information from DailyMed by common identifiers or terms (e.g., NDC codes, brand/generic names, ingredients). Typical workflows: validate or enrich medical data, build lookups for product details, or present readable summaries of search results for user review.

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
<tr><td style="word-wrap: break-word;">search_type</td><td>True</td><td style="word-wrap: break-word;">ndc \| drug_name \| set_id \| ingredient</td><td style="word-wrap: break-word;">Determines the field DailyMed is queried by. 'ndc' searches product codes, 'drug_name' searches by product name (brand/generic), 'set_id' fetches a specific SPL by its set ID, and 'ingredient' searches by active ingredient.</td><td style="word-wrap: break-word;">drug_name</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The search term corresponding to the selected search_type. Hyphens/spaces in NDC codes are allowed and will be normalized.</td><td style="word-wrap: break-word;">aspirin</td></tr>
<tr><td style="word-wrap: break-word;">limit</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of results to return (where applicable).</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">exact_match</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Use exact matching where supported. Applies to 'drug_name' and 'ingredient' searches.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">include_inactive</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Intended to include inactive products. Note: This input is currently not applied to the search and has no effect.</td><td style="word-wrap: break-word;">False</td></tr>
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
<tr><td style="word-wrap: break-word;">results_json</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Raw JSON string of the result list (or single result for set_id). Contains DailyMed/OpenFDA fields such as title, setid, openfda, active_ingredient, product_ndc, dosage_form, route, etc.</td><td style="word-wrap: break-word;">[{"title": "ASPIRIN", "setid": "...", "openfda": {"brand_name": ["ASPIRIN"]}}]</td></tr>
<tr><td style="word-wrap: break-word;">formatted_results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable multi-line summary of the returned results, including key fields like title, brand/generic name, manufacturer, ingredients, dosage form, route, and sample NDCs.</td><td style="word-wrap: break-word;">DailyMed Search Results (Drug Name)\n==================================================\n1. Title: ASPIRIN\n   Set ID: ...\n   Brand Name: ASPIRIN\n   Manufacturer: ...</td></tr>
<tr><td style="word-wrap: break-word;">result_count</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of results returned. For set_id, this is 1 if found, else 0.</td><td style="word-wrap: break-word;">5</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Exact match behavior only applies to 'drug_name' and 'ingredient' searches; it is not used for 'ndc' or 'set_id'.
- The 'include_inactive' input is present but not currently used in the query; results are unaffected by its value.
- NDC inputs may include hyphens or spaces; they are normalized before querying.
- On no results, the node returns an empty JSON array string, a 'No results found' message, and result_count = 0.
- On errors (e.g., network issues), the node returns a JSON error object, a human-readable 'Error: ...' message, and result_count = 0.
- HTTP requests have a 30-second timeout per request.
- When using 'set_id', the node returns at most one object wrapped as a single-item list in results_json and formatted as a single entry.

## Troubleshooting
- No results for valid query: Confirm the chosen search_type matches the query (e.g., use 'ndc' for NDC codes). Try removing exact_match or increasing limit.
- Exact match returns nothing: Set exact_match to false or adjust the query (exact match is strict and applies only to 'drug_name' and 'ingredient').
- Network or timeout errors: Check connectivity to DailyMed services and retry; the node times out after ~30s.
- Unexpected result fields: DailyMed/OpenFDA schemas can vary by product. Inspect results_json for available fields before downstream processing.
- Set ID query returns 0 results: Verify the SPL set ID is correct and still available on DailyMed.
