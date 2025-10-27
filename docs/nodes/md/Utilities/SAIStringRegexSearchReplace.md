# Regex Search and Replace

Finds all occurrences in a string that match a given regular expression and replaces them with the provided text. Uses Python-style regular expressions and performs a global replacement across the entire input. Ideal for text cleanup, formatting, and pattern-based transformations.

<img src="../../../images/previews/Utilities/SAIStringRegexSearchReplace.png" alt="Preview" style="max-width: 800px; width: 100%;" />

## Usage

Use this node when you need to transform text by pattern, such as redacting sensitive data, normalizing formats, or replacing tokens. Provide the source text, a valid Python regex pattern, and the replacement string; the node returns the fully replaced text.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| text_input| True| STRING | The source text where pattern-based replacements will be performed. | User email: user@example.com |
| regex_pattern| True| STRING | Python regular expression to match within the text. Example placeholder matches any 5-letter word. | \b\w{5}\b |
| replacement_text| True| STRING | Text used to replace each regex match. Can include backreferences like \1 to reuse capture groups. | [REDACTED] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| replaced_text| STRING | The resulting text after applying the regex search-and-replace across the entire input. | User email: [REDACTED] |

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
<img src="../../../images/assets/Utilities/SAIStringRegexSearchReplace/Example.png" alt="Example" style="max-width: 600px; width: 100%;" />

