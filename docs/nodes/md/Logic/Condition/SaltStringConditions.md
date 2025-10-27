# String Condition

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates a boolean condition between two strings using equality, inequality, substring search, regex match, begins-with, or ends-with. A case sensitivity toggle can be applied to normalize both inputs before evaluation. Returns a single boolean result.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltStringConditions.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to branch logic based on string comparisons, such as checking if a value matches a pattern, contains a substring, or has a specific prefix/suffix. Commonly placed before conditional routing or to gate subsequent processing steps based on text content.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">First string to compare.</td><td style="word-wrap: break-word;">Hello World</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Second string or pattern to compare against. Used as the right-hand side for all operations.</td><td style="word-wrap: break-word;">hello</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">STRING (one of: 'a == b', 'a != b', 'a IN b', 'a MATCH REGEX(b)', 'a BEGINSWITH b', 'a ENDSWITH b')</td><td style="word-wrap: break-word;">Specifies the comparison to perform between a and b.</td><td style="word-wrap: break-word;">a IN b</td></tr>
<tr><td style="word-wrap: break-word;">case_sensitive</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If false, both a and b are lowercased before comparison (applies to all operations, including regex).</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">True if the chosen condition evaluates to true; otherwise false.</td><td style="word-wrap: break-word;">False</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Case handling is applied by converting both a and b to lowercase when case_sensitive is False; this affects regex patterns as well.
- Regex uses a MATCH (re.match) operation, which checks from the start of the string. It does not search the entire string unless your pattern accounts for it.
- For 'a IN b', it checks whether string a is a substring of b.
- 'a BEGINSWITH b' uses a.startswith(b) and 'a ENDSWITH b' uses a.endswith(b).
- Invalid regex patterns return False and are ignored (a warning is logged).
- If an unknown operation is provided or an unexpected error occurs, the node returns False.

## Troubleshooting
- Unexpected regex behavior: Remember this uses re.match (start-anchored). Use patterns like '.*' or specific anchors if you need full-string or anywhere matches, or adjust your pattern accordingly.
- Case-insensitive regex not working as expected: case-insensitivity is implemented by lowercasing both a and b, not via regex flags. Adjust your pattern to the lowercased form or set case_sensitive to True and include inline flags like (?i) in your pattern.
- Comparisons fail due to whitespace: Trim or normalize your strings before input if leading/trailing spaces are not intended.
- Empty strings yield surprising results: Review semantics (e.g., '' IN b is always True). Ensure inputs are validated before comparison.
- Invalid regex pattern: Correct the pattern in b; invalid patterns cause the result to be False.
