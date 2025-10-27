# OpenFDA Drug Product Label

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries the OpenFDA Drug Label (SPL) endpoint to retrieve sections from prescription and OTC drug labeling. Supports both search and count actions over curated label fields (e.g., warnings, adverse reactions), with optional exact matching and result limiting. Returns JSON strings for both results and API metadata.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/OpenFDADProductLabelNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to pull specific sections of FDA drug labels for analysis, enrichment, or downstream text processing. Typical workflows include searching for label warnings or adverse reactions for a given drug name, aggregating counts of labels matching a criterion, or fetching instructions for use for prompt/context generation.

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
<tr><td style="word-wrap: break-word;">field_value</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The value to search for in the selected label field. Used in the OpenFDA query expression.</td><td style="word-wrap: break-word;">aspirin</td></tr>
<tr><td style="word-wrap: break-word;">field</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">The drug label field to query against. Determines which section of the label is searched.</td><td style="word-wrap: break-word;">warnings</td></tr>
<tr><td style="word-wrap: break-word;">action</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">Type of OpenFDA operation: 'search' returns matching records; 'count' returns aggregations over the selected field.</td><td style="word-wrap: break-word;">search</td></tr>
<tr><td style="word-wrap: break-word;">exact_match</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, performs an exact match on the selected field (uses the '.exact' variant of the field).</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">limit</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of results to return from the API. Minimum is 1.</td><td style="word-wrap: break-word;">3</td></tr>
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
<tr><td style="word-wrap: break-word;">results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string of the OpenFDA API results array (or count data when action is 'count').</td><td style="word-wrap: break-word;">[{"id":"...","warnings":["..."],"adverse_reactions":["..."]}]</td></tr>
<tr><td style="word-wrap: break-word;">metadata</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string of the OpenFDA API metadata object, including paging and query info.</td><td style="word-wrap: break-word;">{"results":{"skip":0,"limit":3,"total":123},"disclaimer":"...","license":"..."}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Endpoint used: https://api.fda.gov/drug/label.json
- Available fields include: abuse, adverse reactions, components, drug interactions, effective time, general_precautions, instructions for use, nursing_mothers, overdosage, precautions, warnings
- Exact match appends '.exact' to the selected field, which can reduce recall but improve precision
- When action is 'count', OpenFDA returns aggregation/count data instead of full records
- All inputs are required by the node; defaults are provided for convenience
- Category: SALT/OpenFDA/Drug Labels

## Troubleshooting
- No results returned: Try disabling exact_match, using a broader field (e.g., 'warnings'), or increasing limit
- Network error: Ensure internet connectivity and that api.fda.gov is reachable; retry the request
- JSON decode error: The API response may be malformed or unavailable; retry later
- Count action confusion: If expecting records but received counts, set action to 'search' instead of 'count'
- Unexpected matches: Verify the selected 'field' maps to the desired label section and adjust 'field_value' accordingly
