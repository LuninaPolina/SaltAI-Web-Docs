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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| search_type| True| ndc \| drug_name \| set_id \| ingredient | Determines the field DailyMed is queried by. 'ndc' searches product codes, 'drug_name' searches by product name (brand/generic), 'set_id' fetches a specific SPL by its set ID, and 'ingredient' searches by active ingredient. | drug_name |
| query| True| STRING | The search term corresponding to the selected search_type. Hyphens/spaces in NDC codes are allowed and will be normalized. | aspirin |
| limit| True| INT | Maximum number of results to return (where applicable). | 10 |
| exact_match| False| BOOLEAN | Use exact matching where supported. Applies to 'drug_name' and 'ingredient' searches. | False |
| include_inactive| False| BOOLEAN | Intended to include inactive products. Note: This input is currently not applied to the search and has no effect. | False |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| results_json| STRING | Raw JSON string of the result list (or single result for set_id). Contains DailyMed/OpenFDA fields such as title, setid, openfda, active_ingredient, product_ndc, dosage_form, route, etc. | [{"title": "ASPIRIN", "setid": "...", "openfda": {"brand_name": ["ASPIRIN"]}}] |
| formatted_results| STRING | Human-readable multi-line summary of the returned results, including key fields like title, brand/generic name, manufacturer, ingredients, dosage form, route, and sample NDCs. | DailyMed Search Results (Drug Name)\n==================================================\n1. Title: ASPIRIN\n   Set ID: ...\n   Brand Name: ASPIRIN\n   Manufacturer: ... |
| result_count| INT | Number of results returned. For set_id, this is 1 if found, else 0. | 5 |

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
