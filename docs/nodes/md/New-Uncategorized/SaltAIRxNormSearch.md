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
<tr><td style="word-wrap: break-word;">drug_name</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The drug name or keyword to search in RxNorm.</td><td style="word-wrap: break-word;">acetaminophen</td></tr>
<tr><td style="word-wrap: break-word;">search_all_terms</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, searches all terms (including inactive/variant entries). If false, narrows to active concepts.</td><td style="word-wrap: break-word;">false</td></tr>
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
<tr><td style="word-wrap: break-word;">search_results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string containing the formatted search response, including the original search term, the search_all_terms flag, and the raw RxNorm API results.</td><td style="word-wrap: break-word;">{   "search_term": "acetaminophen",   "search_all_terms": false,   "results": { ... } }</td></tr>
<tr><td style="word-wrap: break-word;">rxcui</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array string of matched RxNorm Concept Unique Identifiers (RxCUIs).</td><td style="word-wrap: break-word;">["161","198440"]</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message describing the outcome.</td><td style="word-wrap: break-word;">Successfully searched for 'acetaminophen' in RxNorm</td></tr>
</tbody>
</table>
</div>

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
