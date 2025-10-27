# Dynamic Text

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds a single output string by replacing placeholder tokens in the provided text with up to 10 optional string inputs. Placeholders must use double-brace syntax like {{input_1}} and will be replaced wherever they occur. This node is useful for templating prompts or messages that are assembled from variable parts.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/SaltDynamicInput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use when you need to compose a dynamic string from multiple variable inputs. Enter a template in the text field (press / to quickly insert available input tokens), then optionally provide values for input_1 through input_10. The node outputs the final compiled string with all matching placeholders replaced.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| text| True| DYNAMIC_STRING | Template string that can include placeholders like {{input_1}} ... {{input_10}}. Press / to insert available input tokens. | Hello {{input_1}}, your order {{input_2}} is {{input_3}}. |
| input_1| False| STRING | Optional replacement value for {{input_1}}. | Alice |
| input_2| False| STRING | Optional replacement value for {{input_2}}. This field becomes visible after input_1 is set. | #12345 |
| input_3| False| STRING | Optional replacement value for {{input_3}}. This field becomes visible after input_2 is set. | ready |
| input_4| False| STRING | Optional replacement value for {{input_4}}. Visible after input_3 is set. | thanks |
| input_5| False| STRING | Optional replacement value for {{input_5}}. Visible after input_4 is set. | extra info |
| input_6| False| STRING | Optional replacement value for {{input_6}}. Visible after input_5 is set. | value 6 |
| input_7| False| STRING | Optional replacement value for {{input_7}}. Visible after input_6 is set. | value 7 |
| input_8| False| STRING | Optional replacement value for {{input_8}}. Visible after input_7 is set. | value 8 |
| input_9| False| STRING | Optional replacement value for {{input_9}}. Visible after input_8 is set. | value 9 |
| input_10| False| STRING | Optional replacement value for {{input_10}}. Visible after input_9 is set. | value 10 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| text| STRING | The compiled string after all applicable placeholders have been replaced with provided input values. | Hello Alice, your order #12345 is ready. |

## Important Notes
- This node performs straightforward placeholder replacement: it replaces every occurrence of {{input_n}} with the corresponding input value.
- If a placeholder appears in the template but its corresponding input value is empty, it will be replaced with an empty string.
- Available placeholder tokens are limited to input_1 through input_10.
- The dynamic text field supports quick insertion of tokens via /. The available options list includes input_1 to input_10.
- Optional inputs are progressively revealed: each input_n is shown only after input_(n-1) is set.
- Output type is a single STRING; there are no additional metadata or structured outputs.

## Troubleshooting
- Placeholders not replaced: Ensure tokens exactly match the pattern {{input_n}} with no extra spaces or mismatched names.
- Unexpected leftover braces: Check for typos like { {input_1} } or single-brace usage; only double-brace {{...}} is recognized.
- Empty output segments: If an input value is blank, its placeholder becomes an empty string. Provide a non-empty value if needed.
- Missing optional inputs: Fields beyond input_1 are hidden until prior inputs are set. Set input_1, then input_2, and so on to reveal additional fields.
- Multiple occurrences not all replaced: The node replaces all occurrences of each placeholder. If some remain, verify the exact spelling and casing.
- Need more than 10 variables: This node supports up to 10 inputs; consider restructuring the template or concatenating results from multiple nodes if more are required.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../images/assets/Inputs/SaltDynamicInput/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

