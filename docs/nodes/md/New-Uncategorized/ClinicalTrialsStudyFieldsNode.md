# ClinicalTrials Study Fields

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves available study field values from ClinicalTrials.gov (API v2) based on optional filters. Returns the raw API response as a JSON-formatted string and a simple metadata JSON with a result count. Useful for exploring which fields/values exist before constructing search or detail queries.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/ClinicalTrialsStudyFieldsNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to inspect field values and available terms from ClinicalTrials.gov to guide downstream search or filtering. Typical workflow: (1) Provide optional filters (type and fields), (2) run the node to see returned field values, (3) use insights to configure search/detail nodes (e.g., selecting valid field names or values).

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
<tr><td style="word-wrap: break-word;">type</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional filter for field types to include in the response. If omitted, the API returns defaults defined by ClinicalTrials.gov.</td><td style="word-wrap: break-word;">study</td></tr>
<tr><td style="word-wrap: break-word;">fields</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of specific fields to include in the response.</td><td style="word-wrap: break-word;">Condition, InterventionName</td></tr>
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
<tr><td style="word-wrap: break-word;">results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON-formatted string of the API response containing requested field values.</td><td style="word-wrap: break-word;">JSON string containing field values and associated data</td></tr>
<tr><td style="word-wrap: break-word;">metadata</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON-formatted string with simple metadata about the response (e.g., result_count).</td><td style="word-wrap: break-word;">{"result_count": 42}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The node returns STRING outputs (not parsed objects); you may need a JSON parsing node downstream to work with the data programmatically.
- Inputs are optional; leaving them blank will request the API defaults.
- The fields input must be comma-separated with no special quoting.
- External API call uses a 30-second timeout; slow or unreachable endpoints will return an error payload.
- On network/JSON errors, the node returns error JSON strings in both outputs rather than raising exceptions.

## Troubleshooting
- If you receive a network error: Check internet connectivity, VPN/proxy settings, and try again; consider reducing load or adding retries if the API is rate-limiting.
- If results are empty: Remove or relax the type/fields filters to ensure requested fields exist in ClinicalTrials.gov.
- If downstream parsing fails: Ensure you parse the results output as JSON before attempting to access keys.
- If you see unexpected fields or formats: Verify field names and spelling; consult ClinicalTrials.gov API v2 documentation for valid field identifiers.
- If responses are large: Limit the fields input to only those you need to reduce payload size.
