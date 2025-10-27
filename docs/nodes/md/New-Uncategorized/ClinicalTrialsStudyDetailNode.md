# ClinicalTrials Study Detail

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves detailed information for a specific clinical study from ClinicalTrials.gov using its NCT ID. Supports JSON or CSV output and optional control over which fields are returned, as well as the markup formatting for text-rich fields. Returns the raw results along with basic metadata about the response.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/ClinicalTrialsStudyDetailNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a known NCT ID and need the full study details (e.g., after a search or from an external reference). Place it in workflows that need to fetch, review, or transform a single study’s data, choosing JSON for structured processing or CSV for spreadsheet-style handling.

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
<tr><td style="word-wrap: break-word;">nct_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The ClinicalTrials.gov identifier for the study to retrieve.</td><td style="word-wrap: break-word;">NCT04000165</td></tr>
<tr><td style="word-wrap: break-word;">format</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Response format for returned data.</td><td style="word-wrap: break-word;">json</td></tr>
<tr><td style="word-wrap: break-word;">markupFormat</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Markup formatting for text-rich fields in the response.</td><td style="word-wrap: break-word;">markdown</td></tr>
<tr><td style="word-wrap: break-word;">fields</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional, comma-separated list of fields to include in the response. Leave empty to use API defaults.</td><td style="word-wrap: break-word;">NCTId,BriefTitle,OverallStatus,Condition</td></tr>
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
<tr><td style="word-wrap: break-word;">results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The study detail data from ClinicalTrials.gov in the selected format (JSON string or CSV text).</td><td style="word-wrap: break-word;">{ "studies": [ ... ] }</td></tr>
<tr><td style="word-wrap: break-word;">metadata</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Basic metadata about the response, such as NCT ID, format, API version (for JSON), or content length (for CSV).</td><td style="word-wrap: break-word;">{ "nct_id": "NCT04000165", "format": "json", "api_version": "2.0" }</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node calls ClinicalTrials.gov API v2 at the /studies/{nct_id} endpoint.
- nct_id must be a valid ClinicalTrials.gov identifier; invalid IDs may return an error response.
- format supports json and csv. Output is always delivered as STRING.
- fields is only sent when non-empty; provide a comma-separated list to limit the response.
- markupFormat controls how markup-type fields are returned (markdown or legacy).
- On network or parsing errors, the node returns simple error JSON strings for both outputs.
- API responses and availability are subject to ClinicalTrials.gov service status and rate limits.

## Troubleshooting
- If results contain an error message: verify the NCT ID is correct and publicly available.
- If you receive a network error: check internet connectivity, firewall rules, or retry later due to possible API downtime.
- If JSON parsing fails: ensure format is set to json; CSV format returns plain text not JSON.
- If returned data lacks expected fields: confirm you did not over-restrict the fields parameter; remove or adjust it.
- If markup looks unexpected: switch markupFormat between markdown and legacy to match your downstream renderer.
