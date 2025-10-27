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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| condition_or_disease| True| STRING | Primary condition or disease search string (maps to query.cond). | lung cancer |
| format| True| ['json', 'csv'] | Output format. 'json' returns a JSON string of studies; 'csv' returns raw CSV text. | json |
| fields| False| STRING | Comma-separated list of fields to include in the response (ClinicalTrials.gov field names). | NCTId,BriefTitle,Condition,OverallStatus,LocationFacilities |
| sort| False| STRING | Sort order for results (e.g., @relevance). | @relevance |
| count_total| False| BOOLEAN | If true, requests total count in response metadata (sets countTotal=true). | True |
| other_terms| False| STRING | General terms to search across text fields (maps to query.term). | immunotherapy randomized |
| location_terms| False| STRING | Location-specific search terms (maps to query.locn). | Boston MA United States |
| title_acronym| False| STRING | Terms to match in title or acronym (maps to query.titles). | KEYNOTE |
| intervention_treatment| False| STRING | Interventions or treatments to match (maps to query.incr). | Pembrolizumab |
| outcome_measures| False| STRING | Outcome measure terms to match (maps to query.outc). | overall survival |
| sponsor_collaborator| False| STRING | Sponsor or collaborator name terms (maps to query.spons). | Merck Sharp & Dohme |
| lead_sponsor_name| False| STRING | Lead sponsor name (maps to query.lead). | National Cancer Institute (NCI) |
| study_ids| False| STRING | Study identifiers to match (maps to query.id). Accepts comma-separated IDs. | NCT04000165,NCT03234567 |
| patient_search_area| False| STRING | Patient-centric location area search (maps to query.patient). | 50 miles of 02115 |
| filter_overallStatus| False| STRING | Overall status filter (maps to filter.overallStatus). Comma-separated values. | RECRUITING,NOT_YET_RECRUITING |
| filter_ids| False| STRING | Filter by specific IDs (maps to filter.ids). Comma-separated values. | NCT04000165,NCT03234567 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| results| STRING | If format=json: JSON string of the 'studies' array. If format=csv: raw CSV content as a string. | [{ "protocolSection": { ... } }, ...] or "NCTId,BriefTitle,...\nNCT04000165,..." |
| metadata| STRING | JSON string with metadata. For json: includes totalStudies, query, apiVersion. For csv: includes format, content_length, query. | {"total_studies": 123, "query": "lung cancer", "api_version": "2.0"} |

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
