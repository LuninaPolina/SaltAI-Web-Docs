# API Fetcher

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches data from healthcare-related APIs with optional presets and parallel execution. Supports a simplified flow: choose a preset or a custom URL, optionally add a Bearer token and JSON query parameters, and fetch results with automatic response-type detection. Includes built-in retry logic, basic error handling, and aggregates results when running batch requests in parallel.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAPIFetcher.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to retrieve data from FHIR resources and other common healthcare APIs without writing code. Select a preset endpoint or "custom" for your own URL. For multiple requests, switch to parallel mode and provide a JSON array of request objects. The node returns response data, a status message, success flag, status code, response headers (as JSON), and response time.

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
<tr><td style="word-wrap: break-word;">preset_endpoint</td><td>True</td><td style="word-wrap: break-word;">CHOICE[custom\|fhir_patients\|fhir_observations\|fhir_medications\|fhir_conditions\|fhir_diagnostic_reports\|covid_tracker\|drug_interaction_checker\|medical_codes_icd10\|clinical_trials]</td><td style="word-wrap: break-word;">Select a predefined healthcare API endpoint or choose 'custom' to use a specific URL.</td><td style="word-wrap: break-word;">fhir_patients</td></tr>
<tr><td style="word-wrap: break-word;">api_url</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Full API URL to fetch when the preset is 'custom'. Ignored if a preset endpoint other than 'custom' is selected.</td><td style="word-wrap: break-word;">https://hapi.fhir.org/baseR4/Patient</td></tr>
<tr><td style="word-wrap: break-word;">execution_mode</td><td>True</td><td style="word-wrap: break-word;">CHOICE[single\|parallel]</td><td style="word-wrap: break-word;">Choose 'single' for one request or 'parallel' to run multiple requests concurrently.</td><td style="word-wrap: break-word;">single</td></tr>
<tr><td style="word-wrap: break-word;">max_workers</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of concurrent workers when execution_mode is 'parallel'.</td><td style="word-wrap: break-word;">4</td></tr>
<tr><td style="word-wrap: break-word;">batch_requests</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array of request configs used in parallel mode. Each item can include 'url' and 'params'. Only GET is used in this simplified flow.</td><td style="word-wrap: break-word;">[{"url": "https://hapi.fhir.org/baseR4/Patient", "params": "{\"name\": \"John\"}"}, {"url": "https://hapi.fhir.org/baseR4/Observation", "params": "{\"_count\": 5}"}]</td></tr>
<tr><td style="word-wrap: break-word;">auth_token</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Authentication token sent as a Bearer token in the Authorization header.</td><td style="word-wrap: break-word;">eyJhbGciOi...<token>...</td></tr>
<tr><td style="word-wrap: break-word;">query_params</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON object of query parameters applied to the request URL. In parallel mode, each batch item can override this with its own 'params'.</td><td style="word-wrap: break-word;">{"name": "John", "_count": 10}</td></tr>
<tr><td style="word-wrap: break-word;">max_items</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of items to return when the response is a JSON list (single-mode processing).</td><td style="word-wrap: break-word;">10</td></tr>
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
<tr><td style="word-wrap: break-word;">response_data</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The fetched data. For JSON responses, this is a pretty-printed JSON string; otherwise raw text/XML as returned.</td><td style="word-wrap: break-word;">{   "resourceType": "Bundle",   "total": 25,   "entry": [ ... ] }</td></tr>
<tr><td style="word-wrap: break-word;">status_message</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable message describing the outcome (e.g., items fetched, format detected, or errors).</td><td style="word-wrap: break-word;">Successfully fetched 10 items from API</td></tr>
<tr><td style="word-wrap: break-word;">success</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">True if the request completed successfully (in parallel mode, true if at least one request succeeded).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">status_code</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">HTTP status code for single requests. In parallel mode, returns 200 for the aggregated operation.</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">response_headers</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Response headers as a JSON string. In parallel mode, contains an execution_log array instead.</td><td style="word-wrap: break-word;">{"content-type": "application/fhir+json;charset=UTF-8", "date": "..."}</td></tr>
<tr><td style="word-wrap: break-word;">response_time</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Total time taken to complete the request(s), in seconds.</td><td style="word-wrap: break-word;">1.42</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Preset vs custom URL: If preset_endpoint is not 'custom', the preset URL is used and api_url is ignored.
- Authentication: The auth_token, when provided, is sent as 'Authorization: Bearer <token>'.
- Query parameters must be provided as a JSON object string. Invalid JSON is ignored with a warning.
- Single-mode uses a GET request to the resolved URL with optional query params; response format is auto-detected as JSON, XML, or text.
- When response is JSON and a top-level list, the node limits items to max_items (single mode).
- Parallel mode expects batch_requests as a JSON array. Each item supports 'url' and 'params' fields. Requests are executed as GET.
- Parallel aggregation returns: response_data as JSON array of each result string, status_code as 200, success true if at least one succeeded, and response_headers containing an execution_log.
- Built-in retry: up to 3 attempts with simple backoff; default per-request timeout ~30 seconds.
- Headers include a default User-Agent and Authorization when token provided.
- Sensitive data: Ensure compliance (e.g., HIPAA) when fetching patient data.

## Troubleshooting
- Invalid query_params or batch_requests JSON: Ensure strings are valid JSON (objects for query_params and arrays for batch_requests).
- 401/403 errors: Verify auth_token is correct and the API requires a Bearer token for the selected endpoint.
- Timeouts in parallel mode: Reduce batch size or increase max_workers cautiously; check network/API latency.
- Unexpected response format: If the API returns non-JSON data, response_data will be raw text/XML; adjust downstream nodes accordingly.
- Getting no results with a preset: Confirm that the selected preset supports your query parameters; try removing filters or switching to 'custom' with a known-good URL.
- Parallel logs: Inspect response_headers (execution_log) for per-request SUCCESS/ERROR/TIMEOUT lines to identify failing batch items.
- Max items limit: If your JSON response is truncated, increase max_items (single mode) or handle the full list in parallel mode where a higher limit is used internally.
