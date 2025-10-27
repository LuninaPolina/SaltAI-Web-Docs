# JSON: From String

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Parses a JSON-formatted string and returns the corresponding data structure. If the input is empty, whitespace, or invalid JSON, the node returns None. Intended for safely converting string payloads (e.g., API responses) into usable data.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonFromString.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have JSON content as a string and need to work with it as data in a workflow. Typical flow: fetch or construct a JSON string -> JSON: From String -> operate on the parsed data (e.g., JSON: Get Value, JSON: Filter, or merge with other data).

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
<tr><td style="word-wrap: break-word;">json_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The JSON text to parse. Must be valid JSON (double-quoted keys/strings, no trailing commas). Multiline input is supported.</td><td style="word-wrap: break-word;">{"user":{"id":123,"name":"Alex"},"active":true}</td></tr>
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
<tr><td style="word-wrap: break-word;">data</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The parsed data from the JSON string. Returns a dict/list/number/boolean/null depending on the JSON input, or None if parsing fails.</td><td style="word-wrap: break-word;">{'user': {'id': 123, 'name': 'Alex'}, 'active': True}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Parsing invalid, empty, or whitespace-only strings returns None.
- JSON requires double quotes for keys and string values; single quotes are not valid JSON.
- The output type varies based on the JSON content (object -> dict, array -> list, number -> int/float, true/false -> boolean, null -> None).
- If you need to confirm validity before parsing, use the JSON: Validate node.
- To convert data back to a JSON string, use the JSON: To String node.

## Troubleshooting
- If output is None: ensure the input is valid JSON (no trailing commas, proper double quotes, balanced braces/brackets).
- If boolean or null values look unexpected: remember JSON booleans are true/false and null maps to None.
- If special characters display incorrectly: ensure the input string is correctly encoded (UTF-8) and not escaped twice.
- If you only need to check validity without parsing, run the JSON: Validate node first.
- If downstream nodes cannot find keys, verify the parsed structure matches expectations and that you’re using correct key paths (e.g., with JSON: Get Value).
