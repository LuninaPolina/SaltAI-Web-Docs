# RxTerms Information

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves RxTerms details from RxNorm for one or more RXCUI identifiers. It returns JSON-formatted strings containing the full RxTerms response and extracted fields such as full name, strength, route, and dose forms. Supports a single RXCUI or a JSON array of RXCUIs provided as a string.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxTermsInfo.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need standardized RxTerms metadata for RxNorm concepts, e.g., to enrich medication entities with display name, strength, route, and dose form. Provide an RXCUI (or a JSON array string of multiple RXCUIs) to obtain per-RXCUI mappings for these fields, suitable for downstream parsing or UI display.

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
<tr><td style="word-wrap: break-word;">rxcui</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">RxNorm Concept Unique Identifier. Accepts a single RXCUI (e.g., "313") or a JSON array string of RXCUIs (e.g., "[\"313\", \"1234\"]").</td><td style="word-wrap: break-word;">313</td></tr>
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
<tr><td style="word-wrap: break-word;">rxterms_info</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string mapping each input RXCUI to the full RxTerms API response for that RXCUI.</td><td style="word-wrap: break-word;">{   "313": {     "rxtermsProperties": {       "fullName": "Acetaminophen 325 MG Oral Tablet",       "strength": "325 MG",       "route": "ORAL",       "rxnormDoseForm": "Oral Tablet"     }   } }</td></tr>
<tr><td style="word-wrap: break-word;">full_name</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string mapping RXCUI to its RxTerms fullName.</td><td style="word-wrap: break-word;">{   "313": "Acetaminophen 325 MG Oral Tablet" }</td></tr>
<tr><td style="word-wrap: break-word;">strength</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string mapping RXCUI to its strength value from RxTerms.</td><td style="word-wrap: break-word;">{   "313": "325 MG" }</td></tr>
<tr><td style="word-wrap: break-word;">route</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string mapping RXCUI to its administration route.</td><td style="word-wrap: break-word;">{   "313": "ORAL" }</td></tr>
<tr><td style="word-wrap: break-word;">forms</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string mapping RXCUI to its RxNorm dose form.</td><td style="word-wrap: break-word;">{   "313": "Oral Tablet" }</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Inputs can be a single RXCUI or a JSON array string of RXCUIs; the node returns JSON strings mapping each RXCUI to values.
- If an RXCUI is empty or an error occurs, that RXCUI will map to empty values, and on fatal errors all outputs may be "{}".
- Outputs are JSON strings; parse them downstream if you need object structures.
- The node relies on an external RxNorm/RxTerms service via RxNormAPI; service availability and network connectivity affect results.
- Dose form is provided under the key rxnormDoseForm in the source and exposed as 'forms' output.

## Troubleshooting
- Invalid JSON array input: Ensure the rxcui input is either a plain RXCUI like "313" or a properly escaped JSON array string such as "[\"313\", \"1234\"]".
- Empty outputs ("{}"): This indicates an exception occurred; verify network connectivity and service availability, and check logs.
- Missing fields for a specific RXCUI: The API may not return rxtermsProperties for that concept; confirm the RXCUI is valid in RxNorm.
- Blank values for a given RXCUI: The node sets empty strings when errors occur per-RXCUI; re-run with valid RXCUIs and confirm API responses.
- Unexpected formatting: Remember outputs are indented JSON strings; trim or parse as needed before consumption.
