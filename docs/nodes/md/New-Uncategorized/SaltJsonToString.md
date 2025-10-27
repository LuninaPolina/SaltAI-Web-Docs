# JSON: To String

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts any input data to a JSON-formatted string. Supports pretty (indented) or compact output. Non-JSON-serializable values are safely converted to strings to avoid failures.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonToString.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need a stable JSON string representation of data (dicts, lists, numbers, booleans, None, or mixed inputs) for logging, display, storage, or transmission. Commonly paired with JSON: From String for round-tripping data or with other nodes that expect STRING input.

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
<tr><td style="word-wrap: break-word;">input</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Any data to convert into a JSON string. Dicts/lists are serialized; numbers/booleans are preserved; None becomes null; unknown/custom objects are converted to their string representation.</td><td style="word-wrap: break-word;">{'user': {'id': 1, 'name': 'Ada'}, 'active': True}</td></tr>
<tr><td style="word-wrap: break-word;">pretty</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, output is indented and human-readable; if false, output is compact (no extra spaces/newlines).</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">json_string</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON-formatted string representation of the input.</td><td style="word-wrap: break-word;">{   "user": {     "id": 1,     "name": "Ada"   },   "active": true }</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If the input is already a JSON string, the node will produce a JSON string of that string (i.e., it will be quoted and escaped). Parse it first with JSON: From String if you want normalized JSON.
- Non-serializable/custom objects are converted to strings to prevent errors, which may lose structure.
- Booleans are output as true/false and None is output as null.
- Unicode characters are preserved (ASCII escaping is disabled).
- Pretty is enabled by default; disable it for more compact output or when size matters.

## Troubleshooting
- Output shows escaped quotes or double-quoted JSON: Your input was a STRING; use JSON: From String before this node to normalize.
- Unexpected "null" output: The input was None (or an empty/invalid string parsed as None upstream). Verify upstream nodes.
- Lost structure or unexpected text for custom objects: The node stringifies unknown types. Convert such objects to dict/list before passing them in.
- Output too large or slow to transmit: Set pretty to false to minimize size.
- Downstream system requires ASCII-only: The node preserves Unicode; if ASCII is required, add a downstream conversion step to escape or transliterate characters.
