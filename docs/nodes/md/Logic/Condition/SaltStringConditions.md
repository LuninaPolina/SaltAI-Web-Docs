# String Condition

Evaluates a boolean condition between two strings. Supports equality/inequality, substring checks, regex match, and prefix/suffix checks. You can toggle case sensitivity to control comparisons.

![Preview](../../images/Logic/Condition/SaltStringConditions.png)

## Usage

Use this node to branch logic or validate text before further processing. Common in workflows where text inputs determine flow (e.g., routing based on keywords, validating formats with regex, or comparing user inputs).

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| STRING | Left-hand string to evaluate. | Hello |
| b| True| STRING | Right-hand string to compare against or use as pattern/container. | Hello World |
| operation| True| CHOICE | The comparison to perform. Options: a == b, a != b, a IN b, a MATCH REGEX(b), a BEGINSWITH b, a ENDSWITH b. | a IN b |
| case_sensitive| True| BOOLEAN | If false, both strings are lowercased before evaluation (affects all operations including regex). | True |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | True if the selected string condition evaluates to true; otherwise false. | True |

## Important Notes
- Case sensitivity: when disabled, both a and b are converted to lowercase before comparison (including regex).
- Regex uses a MATCH operation (re.match), which attempts to match at the start of string a. Use leading .* or appropriate anchors if you expect mid-string matches.
- Operation behaviors: a IN b checks if a is a substring of b; BEGINSWITH/ENDSWITH use standard prefix/suffix checks.
- Invalid regex patterns result in False and log a warning.
- Inputs are single-line strings (multiline entry is disabled).

## Troubleshooting
- Unexpected False with regex: ensure your pattern matches from the start or adjust with appropriate regex (e.g., use ^ or .* as needed).
- Unexpected case behavior: set case_sensitive to false if you intend a case-insensitive comparison.
- a IN b not matching: verify that a is the smaller substring and b is the larger container string.
- Regex error: if result is always False with 'a MATCH REGEX(b)', confirm b is a valid regex pattern.
- Leading/trailing spaces can affect equality/prefix/suffix checks; trim strings if necessary.
