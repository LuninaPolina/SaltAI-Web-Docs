# Primitive Value Converter

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts an input value into a different primitive structure or representation. Supports STRING, LIST, and DICT outputs with flexible parsing of strings (CSV-style, key:value pairs, and simple list-like lines). Allows element/value casting via sub_data_type and targeted extraction from lists/dicts using an index or key.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltPrimitiveConverter.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to normalize or reshape data between nodes—e.g., turning text into a list or dict, pretty-printing any value as JSON, or extracting a specific element from a collection and casting it. It’s particularly useful when upstream nodes produce mixed formats (strings, lists, dicts) and downstream nodes require a specific type.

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
<tr><td style="word-wrap: break-word;">input_value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The value to convert. Can be a string, list, dict, or other primitive. Strings can be parsed into lists or dicts based on content.</td><td style="word-wrap: break-word;">name: John, age: 30</td></tr>
<tr><td style="word-wrap: break-word;">output_type</td><td>True</td><td style="word-wrap: break-word;">STRING (choice)</td><td style="word-wrap: break-word;">Target output type. Supports STRING, LIST, or DICT as effective outputs for conversion and formatting.</td><td style="word-wrap: break-word;">DICT</td></tr>
<tr><td style="word-wrap: break-word;">sub_data_type</td><td>False</td><td style="word-wrap: break-word;">STRING (choice)</td><td style="word-wrap: break-word;">How to cast elements/values inside LIST/DICT (or when parsing strings). Options: ORIGIN (keep original), STRING, INT, FLOAT, BOOLEAN.</td><td style="word-wrap: break-word;">INT</td></tr>
<tr><td style="word-wrap: break-word;">index_or_key</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">When outputting STRING or when sub_data_type is STRING for a list/dict input, you can extract a single element by index (for lists) or by key (for dicts), then cast/return that single value.</td><td style="word-wrap: break-word;">0</td></tr>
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
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The converted value in the requested type. Typically a pretty-printed STRING, a LIST, or a DICT depending on output_type.</td><td style="word-wrap: break-word;">{'name': 'John', 'age': 30}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- STRING output behavior: If index_or_key is empty and output_type is STRING, the node returns a pretty-printed JSON string of the entire input.
- Targeted extraction: If index_or_key is provided and the input is a list/dict, the node extracts that element (list index must be numeric) and returns it cast to sub_data_type.
- LIST/DICT parsing from strings: Comma-separated values without colons become a LIST. Comma-separated key:value segments become a DICT when output_type is DICT. Multiline strings support 'key: value' lines and simple list item patterns like '- item' or '1) item'.
- Element casting: sub_data_type applies to elements of lists and dict values during conversion. Use ORIGIN to preserve original element types.
- Unsupported direct conversion: INT, FLOAT, and BOOLEAN as output_type are not produced directly by this node. Requests for these types default to a LIST output with a warning.
- Defaults on error: On parse or access errors, the node falls back to a sensible default (e.g., empty string for STRING, [] for LIST, {} for DICT).

## Troubleshooting
- Invalid index_or_key: If extracting from a list/dict fails (bad index/key), the node logs a warning and returns an empty string for STRING output. Ensure list indices are integers and keys exist.
- Unexpected output type: Requesting INT/FLOAT/BOOLEAN as output_type results in a LIST output fallback. Use LIST or DICT as output_type and control element casting via sub_data_type.
- String parsing not as expected: For dict parsing from a string, include ':' in each pair and set output_type to DICT. For simple lists from a string, avoid colons and separate items with commas or use list-like lines.
- Mixed or numeric lines in multiline input: Lines that match 'key: value' become dict entries; lines like '- item' or '1) item' become list items; standalone numeric lines may be parsed as floats. Adjust the input format or sub_data_type if results differ from expectations.
