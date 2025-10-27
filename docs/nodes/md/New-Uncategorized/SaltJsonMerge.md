# JSON: Merge

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Merges two JSON objects into one. Supports shallow merge (json2 overwrites json1 at the top level) and deep merge (recursively combines nested objects while allowing json2 to override conflicting values). Accepts either Python dicts/lists or JSON strings; strings are parsed before merging.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonMerge.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to combine configuration objects, default settings with user overrides, or to assemble JSON from multiple sources. Choose 'deep' to preserve and merge nested structures, or 'shallow' when you want json2 to fully overwrite keys at the top level.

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
<tr><td style="word-wrap: break-word;">json1</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">First JSON input. Can be a dict/list or a JSON string. When both inputs are dicts, this acts as the base object.</td><td style="word-wrap: break-word;">{"a": 1, "b": {"x": 1}}</td></tr>
<tr><td style="word-wrap: break-word;">json2</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Second JSON input to merge into json1. Can be a dict/list or a JSON string. Its values override or are merged into json1 depending on the mode.</td><td style="word-wrap: break-word;">{"b": {"y": 2}, "c": 3}</td></tr>
<tr><td style="word-wrap: break-word;">merge_mode</td><td>True</td><td style="word-wrap: break-word;">["shallow", "deep"]</td><td style="word-wrap: break-word;">Select how to merge. 'shallow': json2 overwrites json1 at the top level. 'deep': nested dicts are merged recursively, with json2 taking precedence on conflicts.</td><td style="word-wrap: break-word;">deep</td></tr>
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
<tr><td style="word-wrap: break-word;">merged_data</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Result of merging json1 and json2 according to the selected mode. Typically a dict when both inputs are dicts; otherwise follows json2 when inputs are not compatible for merging.</td><td style="word-wrap: break-word;">{"a": 1, "b": {"x": 1, "y": 2}, "c": 3}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Inputs can be provided as JSON strings or Python dicts/lists; strings are parsed before merging.
- When both inputs are not dicts, the node returns json2 as the result.
- Shallow merge replaces entire values at a key; deep merge only recurses into nested dicts. Lists and non-dict values are overwritten by json2 in both modes.
- Invalid or unparsable JSON strings are treated as empty objects during parsing.

## Troubleshooting
- Merged result is not as expected: Ensure both inputs are JSON objects (dicts). If one is not a dict, the node will return json2 as-is.
- Nested values not combining: Use 'deep' merge mode; 'shallow' will fully overwrite nested objects at the top level.
- Lists are not merged: The node does not merge arrays element-wise; json2's list replaces json1's list.
- Got empty or missing fields after merging: Verify that input JSON strings are valid and parseable; otherwise they default to empty objects before merge.
