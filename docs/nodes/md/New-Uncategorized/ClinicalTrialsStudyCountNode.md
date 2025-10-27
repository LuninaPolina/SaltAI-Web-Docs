# ClinicalTrials Study Count

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries ClinicalTrials.gov to retrieve the count of studies matching a disease/condition query. Returns a results string (JSON body or raw CSV) and a metadata string with key info such as total studies and API version when JSON is selected. Designed for quick, high-level counts rather than full record retrieval.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/ClinicalTrialsStudyCountNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need the number of clinical studies for a given condition or disease keyword (e.g., to size a dataset or validate search terms) without downloading full study records. Typically placed early in a workflow to guide subsequent filtering or detailed retrieval nodes (e.g., Study Search or Study Detail).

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
<tr><td style="word-wrap: break-word;">condition_or_disease</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Search query term(s) for the condition or disease. This maps to the ClinicalTrials.gov query.cond parameter.</td><td style="word-wrap: break-word;">lung cancer</td></tr>
<tr><td style="word-wrap: break-word;">format</td><td>True</td><td style="word-wrap: break-word;">COMBO</td><td style="word-wrap: break-word;">Response format. JSON yields structured metadata including total study count; CSV returns raw text content.</td><td style="word-wrap: break-word;">json</td></tr>
<tr><td style="word-wrap: break-word;">fields</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional comma-separated list of fields to include in the response. Useful mainly when using non-JSON formats or when you need specific fields alongside JSON results.</td><td style="word-wrap: break-word;">NCTId,BriefTitle</td></tr>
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
<tr><td style="word-wrap: break-word;">results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Primary response: for JSON, a stringified JSON object that includes the API response data and a convenience summary (e.g., total_studies). For CSV, the raw CSV text.</td><td style="word-wrap: break-word;">{   "data": {"totalStudies": 1245, "minRank": 1, "maxRank": 10, "apiVersion": "2.0"},   "query": "lung cancer",   "total_studies": 1245,   "min_rank": 1,   "max_rank": 10,   "api_version": "2.0" }</td></tr>
<tr><td style="word-wrap: break-word;">metadata</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Stringified JSON with supplemental metadata. For JSON format: includes query, format, and API version. For CSV format: includes query and content_length.</td><td style="word-wrap: break-word;">{   "query": "lung cancer",   "format": "json",   "api_version": "2.0" }</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Only JSON and CSV formats are available in the node inputs. JSON is recommended when you need the total_studies value and structured metadata.
- Network, parsing, or unexpected errors return error strings in both outputs (e.g., {"error": "Network error"}). Handle these in downstream nodes.
- When format is JSON, the results output includes a convenience total_studies field derived from the ClinicalTrials.gov response.
- The optional fields input is passed to the API; leaving it empty returns default fields. It does not affect the count itself.
- Calls ClinicalTrials.gov API v2 and may be subject to rate limits or availability. A 30-second timeout is used for requests.

## Troubleshooting
- No results or unexpectedly low counts: Verify the condition_or_disease term spelling and specificity. Try broader or alternative terms.
- Received error outputs: Check network connectivity, retry later, or reduce request frequency in case of API rate limiting.
- CSV output too large or unwieldy: Prefer JSON format to access count and key metadata without handling large text blobs.
- fields parameter ignored for counting: This is expected; the count is determined by the query, not the fields requested.
