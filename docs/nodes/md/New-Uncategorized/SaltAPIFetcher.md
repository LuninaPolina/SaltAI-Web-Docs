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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| preset_endpoint| True| CHOICE[custom\|fhir_patients\|fhir_observations\|fhir_medications\|fhir_conditions\|fhir_diagnostic_reports\|covid_tracker\|drug_interaction_checker\|medical_codes_icd10\|clinical_trials] | Select a predefined healthcare API endpoint or choose 'custom' to use a specific URL. | fhir_patients |
| api_url| True| STRING | Full API URL to fetch when the preset is 'custom'. Ignored if a preset endpoint other than 'custom' is selected. | https://hapi.fhir.org/baseR4/Patient |
| execution_mode| True| CHOICE[single\|parallel] | Choose 'single' for one request or 'parallel' to run multiple requests concurrently. | single |
| max_workers| False| INT | Number of concurrent workers when execution_mode is 'parallel'. | 4 |
| batch_requests| False| STRING | JSON array of request configs used in parallel mode. Each item can include 'url' and 'params'. Only GET is used in this simplified flow. | [{"url": "https://hapi.fhir.org/baseR4/Patient", "params": "{\"name\": \"John\"}"}, {"url": "https://hapi.fhir.org/baseR4/Observation", "params": "{\"_count\": 5}"}] |
| auth_token| False| STRING | Authentication token sent as a Bearer token in the Authorization header. | eyJhbGciOi...<token>... |
| query_params| False| STRING | JSON object of query parameters applied to the request URL. In parallel mode, each batch item can override this with its own 'params'. | {"name": "John", "_count": 10} |
| max_items| False| INT | Maximum number of items to return when the response is a JSON list (single-mode processing). | 10 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| response_data| STRING | The fetched data. For JSON responses, this is a pretty-printed JSON string; otherwise raw text/XML as returned. | {   "resourceType": "Bundle",   "total": 25,   "entry": [ ... ] } |
| status_message| STRING | Human-readable message describing the outcome (e.g., items fetched, format detected, or errors). | Successfully fetched 10 items from API |
| success| BOOLEAN | True if the request completed successfully (in parallel mode, true if at least one request succeeded). | True |
| status_code| INT | HTTP status code for single requests. In parallel mode, returns 200 for the aggregated operation. | 200 |
| response_headers| STRING | Response headers as a JSON string. In parallel mode, contains an execution_log array instead. | {"content-type": "application/fhir+json;charset=UTF-8", "date": "..."} |
| response_time| FLOAT | Total time taken to complete the request(s), in seconds. | 1.42 |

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
