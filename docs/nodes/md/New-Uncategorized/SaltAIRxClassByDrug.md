# Drug Classes

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves drug classification information for a given RxNorm Concept Unique Identifier (RXCUI) using the RxClass API endpoint getClassesByRxNormDrugId. Returns a JSON string containing the classes along with the selected classification system and a status message. Validates inputs and forwards any upstream API errors in a readable JSON format.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxClassByDrug.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you already have an RXCUI for a drug and need to see its classes across one or more classification systems (e.g., ATC, SNOMEDCT, MEDRT). Typically, you would first resolve a drug name or NDC to an RXCUI (e.g., using another node that finds RxCUI), then feed that RXCUI here to retrieve the drug’s classifications. Choose a specific classification system or use ALL to retrieve across supported sources.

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
<tr><td style="word-wrap: break-word;">rxcui</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The RxNorm Concept Unique Identifier for the drug whose classes you want to retrieve. Must be a non-empty string.</td><td style="word-wrap: break-word;">83367</td></tr>
<tr><td style="word-wrap: break-word;">classification_system</td><td>True</td><td style="word-wrap: break-word;">CHOICE (from RxNormAPI.drug_class_source_relations())</td><td style="word-wrap: break-word;">Which classification system to query. Options are provided by the RxNormAPI and typically include systems like ALL, ATC, SNOMEDCT, MEDRT, etc.</td><td style="word-wrap: break-word;">ALL</td></tr>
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
<tr><td style="word-wrap: break-word;">drug_classes</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string including the RXCUI, the chosen classification system, and the classes returned by the RxClass API.</td><td style="word-wrap: break-word;">{   "rxcui": "83367",   "classification_system": "ALL",   "classes": { ... } }</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A status message indicating success or describing any error encountered.</td><td style="word-wrap: break-word;">Successfully retrieved drug classes for RXCUI 83367</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Input rxcui is required; if it is empty or whitespace, the node returns an error status and empty JSON.
- classification_system choices are sourced from RxNormAPI.drug_class_source_relations(); use ALL to query across available systems.
- If the upstream API returns an error, the node returns that error inside the drug_classes JSON and a status beginning with "API Error:".
- Output drug_classes is a stringified JSON object suitable for downstream parsing or display.

## Troubleshooting
- Empty or whitespace RXCUI: Provide a valid RXCUI (e.g., first resolve via a separate node that finds RxCUI from a drug name or NDC).
- API Error in output: Check the classification_system selection and RXCUI validity; retry later in case of temporary API issues.
- Unexpected or empty classes: Verify that the RXCUI corresponds to the intended drug concept and that the chosen classification system supports that drug.
