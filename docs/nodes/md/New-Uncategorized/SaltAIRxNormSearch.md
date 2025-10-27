# RxNorm Drug Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Searches the RxNorm database for drug concepts by name and returns the full search payload and the matched RxCUI identifiers. It supports toggling whether to search all terms or just active ones and provides a status message indicating success or error.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxNormSearch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of an RxNorm workflow to locate drug concepts by name. Feed the resulting rxcui output into downstream nodes (e.g., RxNorm Concept Info, RxTerms Info, Related Concepts) to retrieve detailed properties, NDCs, and relationships. Enable 'search_all_terms' if you need broader matches beyond active concepts.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| drug_name| True| STRING | The drug name or keyword to search in RxNorm. | acetaminophen |
| search_all_terms| True| BOOLEAN | If true, searches all terms (including inactive/variant entries). If false, narrows to active concepts. | false |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| search_results| STRING | JSON string containing the formatted search response, including the original search term, the search_all_terms flag, and the raw RxNorm API results. | {   "search_term": "acetaminophen",   "search_all_terms": false,   "results": { ... } } |
| rxcui| STRING | JSON array string of matched RxNorm Concept Unique Identifiers (RxCUIs). | ["161","198440"] |
| status| STRING | Human-readable status message describing the outcome. | Successfully searched for 'acetaminophen' in RxNorm |

## Important Notes
- Drug name is required; an empty or whitespace-only value returns empty results and an error status.
- The rxcui output is a JSON array string. Downstream nodes expecting a single RXCUI may require selecting or parsing one value.
- search_all_terms broadens matches and may include inactive terms; leaving it false typically restricts to active concepts.
- On API errors, search_results will contain the error payload, rxcui will be an empty array string, and status will begin with 'API Error:'.
- Output fields are JSON strings; if you need to manipulate them programmatically, parse the JSON in downstream steps.

## Troubleshooting
- No results returned: Verify the drug_name spelling or try enabling 'search_all_terms' for broader matching.
- Status shows 'Error: Drug name cannot be empty': Provide a non-empty drug name.
- Status shows 'API Error: ...': Check network connectivity or API availability and retry later.
- rxcui is empty but results exist: Inspect search_results to confirm response structure and ensure matches contain idGroup.rxnormId.
- Downstream node fails on rxcui: Ensure you pass the JSON array string as expected or extract a single RXCUI if the next node requires one.
