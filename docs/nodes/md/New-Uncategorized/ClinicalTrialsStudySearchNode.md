# ClinicalTrials Study Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries the ClinicalTrials.gov v2 /studies endpoint to retrieve studies matching a condition/disease and optional filters. Returns the study list and metadata as strings, supporting JSON results (parsed to JSON strings) or raw CSV content. Includes many optional query parameters such as sort, location, sponsor, outcome, and status filters.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/ClinicalTrialsStudySearchNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to search for clinical studies on ClinicalTrials.gov by condition or disease and refine results with additional terms and filters. Typical workflows include: retrieving studies for a therapeutic area, filtering by recruiting status or sponsors, and feeding results into downstream parsing or summarization nodes. Choose 'json' for structured consumption downstream, or 'csv' for spreadsheet-like processing.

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
<tr><td style="word-wrap: break-word;">condition_or_disease</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Primary condition or disease search string (maps to query.cond).</td><td style="word-wrap: break-word;">lung cancer</td></tr>
<tr><td style="word-wrap: break-word;">format</td><td>True</td><td style="word-wrap: break-word;">['json', 'csv']</td><td style="word-wrap: break-word;">Output format. 'json' returns a JSON string of studies; 'csv' returns raw CSV text.</td><td style="word-wrap: break-word;">json</td></tr>
<tr><td style="word-wrap: break-word;">fields</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of fields to include in the response (ClinicalTrials.gov field names).</td><td style="word-wrap: break-word;">NCTId,BriefTitle,Condition,OverallStatus,LocationFacilities</td></tr>
<tr><td style="word-wrap: break-word;">sort</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Sort order for results (e.g., @relevance).</td><td style="word-wrap: break-word;">@relevance</td></tr>
<tr><td style="word-wrap: break-word;">count_total</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, requests total count in response metadata (sets countTotal=true).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">other_terms</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">General terms to search across text fields (maps to query.term).</td><td style="word-wrap: break-word;">immunotherapy randomized</td></tr>
<tr><td style="word-wrap: break-word;">location_terms</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Location-specific search terms (maps to query.locn).</td><td style="word-wrap: break-word;">Boston MA United States</td></tr>
<tr><td style="word-wrap: break-word;">title_acronym</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Terms to match in title or acronym (maps to query.titles).</td><td style="word-wrap: break-word;">KEYNOTE</td></tr>
<tr><td style="word-wrap: break-word;">intervention_treatment</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Interventions or treatments to match (maps to query.incr).</td><td style="word-wrap: break-word;">Pembrolizumab</td></tr>
<tr><td style="word-wrap: break-word;">outcome_measures</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Outcome measure terms to match (maps to query.outc).</td><td style="word-wrap: break-word;">overall survival</td></tr>
<tr><td style="word-wrap: break-word;">sponsor_collaborator</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Sponsor or collaborator name terms (maps to query.spons).</td><td style="word-wrap: break-word;">Merck Sharp & Dohme</td></tr>
<tr><td style="word-wrap: break-word;">lead_sponsor_name</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Lead sponsor name (maps to query.lead).</td><td style="word-wrap: break-word;">National Cancer Institute (NCI)</td></tr>
<tr><td style="word-wrap: break-word;">study_ids</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Study identifiers to match (maps to query.id). Accepts comma-separated IDs.</td><td style="word-wrap: break-word;">NCT04000165,NCT03234567</td></tr>
<tr><td style="word-wrap: break-word;">patient_search_area</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Patient-centric location area search (maps to query.patient).</td><td style="word-wrap: break-word;">50 miles of 02115</td></tr>
<tr><td style="word-wrap: break-word;">filter_overallStatus</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Overall status filter (maps to filter.overallStatus). Comma-separated values.</td><td style="word-wrap: break-word;">RECRUITING,NOT_YET_RECRUITING</td></tr>
<tr><td style="word-wrap: break-word;">filter_ids</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Filter by specific IDs (maps to filter.ids). Comma-separated values.</td><td style="word-wrap: break-word;">NCT04000165,NCT03234567</td></tr>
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
<tr><td style="word-wrap: break-word;">results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">If format=json: JSON string of the 'studies' array. If format=csv: raw CSV content as a string.</td><td style="word-wrap: break-word;">[{ "protocolSection": { ... } }, ...] or "NCTId,BriefTitle,...\nNCT04000165,..."</td></tr>
<tr><td style="word-wrap: break-word;">metadata</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string with metadata. For json: includes totalStudies, query, apiVersion. For csv: includes format, content_length, query.</td><td style="word-wrap: break-word;">{"total_studies": 123, "query": "lung cancer", "api_version": "2.0"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node queries ClinicalTrials.gov API v2 at the /studies endpoint.
- Only 'json' and 'csv' formats are supported as inputs. For 'csv', results are returned as raw text.
- Optional filters map directly to ClinicalTrials.gov v2 query parameters (e.g., query.cond, query.term, filter.overallStatus). Use valid field names and values per the API.
- The 'fields' input should be a comma-separated list of API field names to limit returned fields.
- Setting count_total=true requests total count; totalStudies appears in metadata for JSON responses.
- Network requests use a 30-second timeout. Errors are returned as JSON strings in both outputs with an 'error' message.
- Results and metadata are returned as strings, suitable for downstream parsing nodes.

## Troubleshooting
- No results returned: Broaden 'condition_or_disease' or remove restrictive filters (e.g., filter_overallStatus). Verify field names in 'fields'.
- Network error: Check internet connectivity, firewall, or API availability. Retry later.
- JSON decode error: Ensure format is set to 'json' when expecting JSON. If using 'csv', parse as text.
- Unexpected metadata or missing total count: Set count_total=true and use format=json.
- Invalid or empty CSV: Verify 'fields' includes valid columns and that the query produces results.
- Rate limiting or timeouts: Reduce request frequency, narrow result size by specifying 'fields' and filters, or retry after waiting.
