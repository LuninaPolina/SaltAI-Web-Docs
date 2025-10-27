# JSON: Get Value

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Extracts a value from JSON data using a dot-separated key path. Supports navigating nested objects and arrays (e.g., items.0.title). If the path is invalid or not found, it returns the provided default value.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonGetValue.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to retrieve specific fields from JSON responses, configuration objects, or structured data produced earlier in a workflow. Typical usage includes extracting a nested field from an API response, reading the first item of a list, or safely accessing optional values with a default fallback.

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
<tr><td style="word-wrap: break-word;">json_data</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">JSON data to read from. Can be a Python dict/list or a JSON string; strings are parsed automatically.</td><td style="word-wrap: break-word;">{"user": {"name": "Sam", "roles": ["admin", "editor"]}}</td></tr>
<tr><td style="word-wrap: break-word;">key_path</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Dot-separated path to the desired value. Use integers to index lists.</td><td style="word-wrap: break-word;">user.name</td></tr>
<tr><td style="word-wrap: break-word;">default_value</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to return if the key path does not exist or resolves to None.</td><td style="word-wrap: break-word;">N/A</td></tr>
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
<tr><td style="word-wrap: break-word;">value</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The value found at the specified key path, or the default value if not found.</td><td style="word-wrap: break-word;">Sam</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Key paths are dot-separated. Use numeric segments to index lists (e.g., items.0.title).
- If json_data is a string, it is parsed as JSON; invalid JSON will result in returning the default value.
- An empty key_path returns the entire json_data (after parsing if it was a string).
- If any segment in the path is missing, out of range, or resolves to None, the node returns default_value.
- Return type is dependent on the resolved value (wildcard): it could be a string, number, boolean, list, dict, or None.

## Troubleshooting
- Path not found: Verify each segment of key_path exists. For lists, ensure indices are valid integers within range.
- Got entire object instead of a field: Ensure key_path is not empty and correctly targets the nested value.
- Unexpected default value returned: Confirm json_data is valid JSON (if provided as a string) and that intermediate values are not None.
- Type mismatch: Remember the output type mirrors the located value; handle accordingly downstream.
