# RxCUI by NDC

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Looks up RxNorm Concept Unique Identifiers (RxCUI) using a National Drug Code (NDC). It queries the RxNorm API and returns both the raw response plus a convenient JSON array of matched RxCUIs. Designed to validate an NDC and quickly map it to one or more RxCUIs for downstream drug information tasks.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxCUIByNDC.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a medication's NDC (e.g., from pharmacy data, packaging, or EHR exports) and need the corresponding RxCUI(s) for further RxNorm-based lookups. Commonly placed early in workflows that proceed to fetch concept properties, names, NDC lists, or related concepts using the returned RxCUI(s).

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
<tr><td style="word-wrap: break-word;">ndc</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The National Drug Code to resolve to RxCUI(s). Accepts a numeric NDC string; dashes may be accepted depending on the RxNorm API. Must not be empty.</td><td style="word-wrap: break-word;">00071015527</td></tr>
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
<tr><td style="word-wrap: break-word;">rxcui_info</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Formatted JSON string containing the input NDC and the full RxNorm API response under rxcui_data.</td><td style="word-wrap: break-word;">{"ndc": "00071015527", "rxcui_data": {"idGroup": {"name": "00071015527", "rxnormId": ["1049630"]}}}</td></tr>
<tr><td style="word-wrap: break-word;">rxcui</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array (as a string) of matched RxCUI(s). Empty array if none were found.</td><td style="word-wrap: break-word;">["1049630"]</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message indicating success or describing the error.</td><td style="word-wrap: break-word;">Successfully retrieved RxCUI for NDC 00071015527</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node returns rxcui as a JSON array encoded as a string (e.g., ["12345"]). Parse it before indexing into elements.
- On errors (empty input, API failures), rxcui_info returns "{}" and rxcui returns an empty string or "[]" depending on the failure path; check status for details.
- The lookup depends on the external RxNorm API; network availability and API rate limits may affect results.
- Input NDC formatting: the default example is undashed. If using dashed formats, ensure compatibility with RxNorm’s rxcui_by_ndc endpoint.

## Troubleshooting
- Error: NDC cannot be empty: Provide a non-empty NDC string.
- API Error: <message>: The RxNorm service returned an error. Retry later, verify NDC formatting, or reduce request rate.
- Received empty rxcui ("[]"): The NDC did not map to any RxCUI. Verify the NDC is valid and active, or try an alternative NDC format (with/without dashes).
- Downstream nodes fail when reading rxcui: Remember rxcui is a JSON array as a string. Parse it to a list before selecting an index.
