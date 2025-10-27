# Regex Search and Replace

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Finds all occurrences in a string that match a given regular expression and replaces them with the provided text. Uses Python-style regular expressions and performs a global replacement across the entire input. Ideal for text cleanup, formatting, and pattern-based transformations.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Utilities/SAIStringRegexSearchReplace.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to transform text by pattern, such as redacting sensitive data, normalizing formats, or replacing tokens. Provide the source text, a valid Python regex pattern, and the replacement string; the node returns the fully replaced text.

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
<tr><td style="word-wrap: break-word;">text_input</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The source text where pattern-based replacements will be performed.</td><td style="word-wrap: break-word;">User email: user@example.com</td></tr>
<tr><td style="word-wrap: break-word;">regex_pattern</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Python regular expression to match within the text. Example placeholder matches any 5-letter word.</td><td style="word-wrap: break-word;">\b\w{5}\b</td></tr>
<tr><td style="word-wrap: break-word;">replacement_text</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Text used to replace each regex match. Can include backreferences like \1 to reuse capture groups.</td><td style="word-wrap: break-word;">[REDACTED]</td></tr>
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
<tr><td style="word-wrap: break-word;">replaced_text</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The resulting text after applying the regex search-and-replace across the entire input.</td><td style="word-wrap: break-word;">User email: [REDACTED]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node uses Python's re.sub: patterns must be valid Python regex.
- All matches are replaced globally; there is no option to limit the number of replacements.
- Flags (e.g., case-insensitive) are not exposed as inputs. To use them, incorporate inline flags in the pattern (e.g., (?i) for case-insensitive).
- Escape backslashes properly in patterns and replacements (e.g., use \\d for digits, or double-escape in UI fields).
- Replacement supports capture group references (e.g., \1, \g<1>) depending on your escaping.
- Invalid regex patterns will cause an error; there is no internal error handling.

## Troubleshooting
- No replacements occur: Verify the regex matches your input. Test simpler patterns or remove anchors/boundaries.
- Unexpected replacements: Tighten the pattern with anchors (^) and ($) or word boundaries (\b), and validate grouping.
- Case-sensitivity issues: Add inline flags like (?i) at the start of your pattern for case-insensitive matching.
- Escaping problems: Ensure backslashes are escaped (e.g., \\b, \\d). If using capture groups in replacement, confirm correct notation (\1 or \g<name>).
- Regex error: If the node errors out, your pattern may be invalid. Simplify and re-test the expression.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Utilities/SAIStringRegexSearchReplace/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

