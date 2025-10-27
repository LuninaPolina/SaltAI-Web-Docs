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
<tr><td style="word-wrap: break-word;">text</td><td>True</td><td style="word-wrap: break-word;">DYNAMIC_STRING</td><td style="word-wrap: break-word;">Template string that can include placeholders like {{input_1}} ... {{input_10}}. Press / to insert available input tokens.</td><td style="word-wrap: break-word;">Hello {{input_1}}, your order {{input_2}} is {{input_3}}.</td></tr>
<tr><td style="word-wrap: break-word;">input_1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_1}}.</td><td style="word-wrap: break-word;">Alice</td></tr>
<tr><td style="word-wrap: break-word;">input_2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_2}}. This field becomes visible after input_1 is set.</td><td style="word-wrap: break-word;">#12345</td></tr>
<tr><td style="word-wrap: break-word;">input_3</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_3}}. This field becomes visible after input_2 is set.</td><td style="word-wrap: break-word;">ready</td></tr>
<tr><td style="word-wrap: break-word;">input_4</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_4}}. Visible after input_3 is set.</td><td style="word-wrap: break-word;">thanks</td></tr>
<tr><td style="word-wrap: break-word;">input_5</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_5}}. Visible after input_4 is set.</td><td style="word-wrap: break-word;">extra info</td></tr>
<tr><td style="word-wrap: break-word;">input_6</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_6}}. Visible after input_5 is set.</td><td style="word-wrap: break-word;">value 6</td></tr>
<tr><td style="word-wrap: break-word;">input_7</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_7}}. Visible after input_6 is set.</td><td style="word-wrap: break-word;">value 7</td></tr>
<tr><td style="word-wrap: break-word;">input_8</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_8}}. Visible after input_7 is set.</td><td style="word-wrap: break-word;">value 8</td></tr>
<tr><td style="word-wrap: break-word;">input_9</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_9}}. Visible after input_8 is set.</td><td style="word-wrap: break-word;">value 9</td></tr>
<tr><td style="word-wrap: break-word;">input_10</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional replacement value for {{input_10}}. Visible after input_9 is set.</td><td style="word-wrap: break-word;">value 10</td></tr>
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
<tr><td style="word-wrap: break-word;">text</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The compiled string after all applicable placeholders have been replaced with provided input values.</td><td style="word-wrap: break-word;">Hello Alice, your order #12345 is ready.</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Inputs/SaltDynamicInput/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

