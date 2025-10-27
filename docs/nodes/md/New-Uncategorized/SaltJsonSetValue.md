# JSON: Set Value

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Sets a value inside JSON-like data using a dot-separated key path. Accepts dicts, lists, or JSON strings, and can create intermediate objects/arrays as needed to place the value at the target path.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonSetValue.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to update or insert a value at a specific location inside nested JSON structures. Common in workflows that enrich API responses, build configuration objects, or prepare structured prompts. Provide the data, the target path (e.g., user.profile.name or items.0.title), and the value to set; the node returns the updated JSON data.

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
<tr><td style="word-wrap: break-word;">json_data</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The JSON data to modify. Can be a Python dict/list or a JSON string representing such data.</td><td style="word-wrap: break-word;">{"user": {"name": "Alice"}, "items": []}</td></tr>
<tr><td style="word-wrap: break-word;">key_path</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Dot-separated path indicating where to set the value. Supports object keys and list indices (numeric segments) for arrays.</td><td style="word-wrap: break-word;">user.profile.bio</td></tr>
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The value to set at the specified path. Can be any JSON-serializable value.</td><td style="word-wrap: break-word;">Senior Developer</td></tr>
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
<tr><td style="word-wrap: break-word;">updated_data</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The input JSON data with the value set at the specified path.</td><td style="word-wrap: break-word;">{"user": {"name": "Alice", "profile": {"bio": "Senior Developer"}}, "items": []}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If json_data is a string, it is parsed as JSON before modification.
- If key_path is empty, the node returns the value itself (effectively replacing the entire data).
- Intermediate objects/arrays are created as needed along the path.
- For array navigation, numeric path segments are treated as indices. Arrays are grown with placeholders to reach the index.
- If a list index segment is not a valid integer, the operation is skipped and the original json_data is returned.
- On errors, the node returns the original json_data without changes.
- WILDCARD typing allows passing through any JSON-compatible type for both input and value.

## Troubleshooting
- Updated data did not change: Verify key_path segments are correct. Non-integer segments used for lists will prevent updates.
- Got original data back: This can occur if the path is incompatible with the current structure (e.g., trying to index into a non-list). Adjust the path or ensure the structure matches.
- Parse errors with string input: Ensure json_data is valid JSON when provided as a string.
- Unexpected full replacement: An empty key_path returns the value itself. Set a non-empty path to update within the structure.
- Array index issues: Ensure indices exist or allow the node to extend arrays by using numeric indices; avoid negative or non-numeric indices.
