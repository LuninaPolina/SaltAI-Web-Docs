# JSON List Processor

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Processes each item in a JSON array concurrently using user-provided Python code. It validates code for safety, executes per-item with configurable worker count and timeout, and returns aggregated results with detailed logs. Designed for simple, parallel transformations on JSON list data.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJSONListProcessor.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a JSON array (e.g., records from an API) and need to transform or enrich each item with short Python logic in parallel. Typical workflow: fetch or prepare a JSON list, write per-item Python code referencing input_data, tune max_workers and timeout_seconds, then feed results_json to downstream nodes (e.g., storage, visualization, or further processing).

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
<tr><td style="word-wrap: break-word;">json_list</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted list/array to process. Each element is passed as input_data to your code in parallel.</td><td style="word-wrap: break-word;">[{"id":1,"title":"Hello","userId":10},{"id":2,"title":"World","userId":20}]</td></tr>
<tr><td style="word-wrap: break-word;">python_code</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Python code executed for each list item. Use input_data (current item), input_index, all_inputs, and logger. Set result and return it (e.g., return result).</td><td style="word-wrap: break-word;">if isinstance(input_data, dict):     result = {         'id': input_data.get('id'),         'title_upper': str(input_data.get('title','')).upper()     } else:     result = {'error':'Invalid item'} return result</td></tr>
<tr><td style="word-wrap: break-word;">max_workers</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of concurrent worker threads used to process items.</td><td style="word-wrap: break-word;">4</td></tr>
<tr><td style="word-wrap: break-word;">timeout_seconds</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Per-item execution timeout in seconds. Overall collection waits up to timeout_seconds * total_items.</td><td style="word-wrap: break-word;">30.0</td></tr>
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
<tr><td style="word-wrap: break-word;">results_json</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string array of per-item results (order corresponds to completion order, not guaranteed to match input order if items time out or error).</td><td style="word-wrap: break-word;">[   {"id":1,"title_upper":"HELLO"},   {"id":2,"title_upper":"WORLD"} ]</td></tr>
<tr><td style="word-wrap: break-word;">execution_log</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Multi-line log summarizing each item’s outcome (SUCCESS, ERROR, TIMEOUT) and any captured stdout/stderr, plus a final summary.</td><td style="word-wrap: break-word;">Item 0: SUCCESS \| Output: ... Item 1: TIMEOUT after 30.0 seconds Processed 2 items. Success: 1, Failed: 1</td></tr>
<tr><td style="word-wrap: break-word;">success_count</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of items processed successfully (no exceptions/timeouts).</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">total_items</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Total number of items in the input JSON list.</td><td style="word-wrap: break-word;">10</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Code safety: certain patterns are blocked (e.g., import os, subprocess, exec(, eval(), file I/O). If detected, execution is rejected.
- Available variables in your code: input_data (current item), input_index (0-based), all_inputs (full list), logger (logging).
- Return a value per item. You can set result and return it; return statements are supported.
- Per-item timeout applies; the overall wait is approximately timeout_seconds * total_items.
- If results contain non-JSON-serializable objects, they are converted to strings, and a warning is appended to the log.
- Input must be a JSON array; objects or invalid JSON cause early errors.
- Execution is concurrent with up to max_workers threads; heavy CPU-bound code may not scale linearly.

## Troubleshooting
- Invalid JSON: Ensure json_list is a valid JSON array string; fix trailing commas or encoding issues.
- Invalid Python code: Remove forbidden operations and fix syntax errors; keep code self-contained and pure (no file/network operations).
- Empty list: The node returns an empty results_json with a message; provide at least one item.
- Timeouts: Increase timeout_seconds or simplify per-item code; check execution_log for TIMEOUT entries.
- Serialization errors: If complex objects appear in results, convert them to basic types (dict, list, str, int, float) before returning.
- Unexpected order or missing results: Items that error or time out produce None and log entries; check execution_log for details.
