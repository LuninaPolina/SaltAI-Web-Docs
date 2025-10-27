# JSON: Validate

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Checks whether an input string is valid JSON. Returns a boolean indicating validity and an error message when invalid. It does not parse or return data; it only validates syntax.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonValidate.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to verify that a string is valid JSON before parsing it or passing it to downstream nodes/services. Typical workflows: after generating JSON text from a model/API, or before feeding a string into JSON: From String or other JSON-processing nodes.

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
<tr><td style="word-wrap: break-word;">json_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The JSON text to validate. Can be multiline. Must be standard-compliant JSON (UTF-8 text).</td><td style="word-wrap: break-word;">{"user": {"id": 1, "name": "Ada"}, "items": [1, 2, 3]}</td></tr>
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
<tr><td style="word-wrap: break-word;">is_valid</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">True if the input string is valid JSON; False otherwise.</td><td style="word-wrap: break-word;">true</td></tr>
<tr><td style="word-wrap: break-word;">error_message</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Empty when valid; otherwise contains the JSON parsing error message (including position information).</td><td style="word-wrap: break-word;">Expecting ',' delimiter: line 1 column 22 (char 21)</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Standard JSON only**: The validator follows strict JSON rules (no comments, no trailing commas, only double-quoted strings).
- **Validation only**: This node does not return parsed data. Use JSON: From String to parse.
- **Input must be a string**: Non-string inputs will produce an invalid result with an 'Unexpected error' message.
- **Empty or whitespace-only strings are invalid**: They will return False with a JSON decode error.
- **Error details**: When invalid, the error message includes the reason and character/line position to help pinpoint issues.

## Troubleshooting
- **Invalid due to quotes or commas**: If you used single quotes or trailing commas, replace single quotes with double quotes and remove trailing commas.
- **Hidden/invalid characters**: If JSON looks correct but fails, check for BOM or hidden characters; re-encode or clean the string.
- **Upstream type mismatch**: If you see 'Unexpected error', ensure the upstream node outputs a STRING, not an object.
- **Large or multiline JSON**: Multiline is supported. If validation still fails, verify structural balance of braces/brackets.
- **Still failing**: Pipe the string through JSON: To String (pretty off) to normalize formatting, then validate again.
