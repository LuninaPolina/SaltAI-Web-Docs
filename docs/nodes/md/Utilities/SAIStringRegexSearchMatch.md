# Regex Search and Match

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Searches an input string using a regular expression and returns all matches. It uses Python’s regex engine to find every occurrence of the pattern. If the pattern includes capturing groups, each match may return the captured groups rather than the full match.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Utilities/SAIStringRegexSearchMatch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to extract substrings from text based on patterns (e.g., emails, dates, IDs, tokens). Connect a string source to text_input, provide a valid regex in regex_pattern, and pass the resulting list to downstream nodes for further processing or display.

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
<tr><td style="word-wrap: break-word;">text_input</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The text to search for regex matches.</td><td style="word-wrap: break-word;">Contact us at support@example.com or sales@example.org.</td></tr>
<tr><td style="word-wrap: break-word;">regex_pattern</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A Python-compatible regular expression used to find matches. Inline flags like (?i) are supported.</td><td style="word-wrap: break-word;">\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b</td></tr>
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
<tr><td style="word-wrap: break-word;">matches</td><td style="word-wrap: break-word;">LIST</td><td style="word-wrap: break-word;">A list of regex matches. If the pattern has no capturing groups, each item is the matched string. If the pattern has capturing groups, each item may be a tuple of captured groups.</td><td style="word-wrap: break-word;">['support@example.com', 'sales@example.org']</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If your regex includes capturing groups, re.findall returns the captured groups (tuples for multiple groups) rather than the full matched text. Use non-capturing groups (?:...) or wrap the whole pattern in a single capturing group if needed.
- The node does not set regex flags automatically. Use inline flags like (?i) for case-insensitive, (?m) for multiline, or (?s) to let '.' match newlines.
- An invalid regex pattern will raise an error; validate and escape characters (use double backslashes in JSON) as needed.
- Performance depends on pattern complexity and input size; very complex patterns on very large text may be slow.

## Troubleshooting
- No matches returned: Verify the pattern is correct for the input text and consider case sensitivity (add (?i) if needed).
- Unexpected tuples in output: Remove capturing groups or convert them to non-capturing groups (?:...) if you want full match strings.
- Regex error ('bad escape' or 'missing ):'): Escape backslashes properly and ensure the pattern is syntactically valid.
- Matches stop at line breaks: Add (?s) to allow '.' to match newlines, or adjust your pattern to account for newlines.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Utilities/SAIStringRegexSearchMatch/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

