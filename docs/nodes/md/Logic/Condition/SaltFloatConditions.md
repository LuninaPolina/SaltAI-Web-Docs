# Float Condition

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Compares two floating-point numbers using a selected relational operator and returns a boolean result. Supports equality, inequality, less/greater-than, and inclusive comparisons. Returns False if an unknown operation is provided or if an error occurs during evaluation.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltFloatConditions.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to evaluate a numeric condition between two float values to drive logic flow (e.g., gating subsequent nodes, branching with an If node, or validating thresholds). Provide two float inputs and choose the operation; the node outputs a single boolean indicating the comparison result.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">First float operand to compare. Value must be within the allowed range.</td><td style="word-wrap: break-word;">3.14</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Second float operand to compare against 'a'. Value must be within the allowed range.</td><td style="word-wrap: break-word;">2.0</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['==', '!=', '<', '>', '<=', '>=']</td><td style="word-wrap: break-word;">Relational operator to apply between 'a' and 'b'.</td><td style="word-wrap: break-word;">>=</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">True if the comparison between 'a' and 'b' using the chosen operation evaluates to true; otherwise False.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Equality checks use exact floating-point comparison (no tolerance/epsilon). Consider precision effects when using '==' or '!='.
- Input ranges are limited to approximately [-9.99999999999e11, 9.99999999999e11].
- UI step is 1.0 for both floats, which may affect how you adjust values interactively.
- All inputs are required; the node returns a single boolean output named 'result'.
- If an unknown operation is provided or an internal error occurs, the node logs a warning/error and returns False.

## Troubleshooting
- Equality comparisons unexpectedly return False: Floating-point precision can cause exact '==' to fail. Consider using inequalities or pre-rounding inputs.
- Output always False: Verify the 'operation' is one of ['==', '!=', '<', '>', '<=', '>='] and that inputs are within the valid range.
- Cannot set precise decimals via UI: The step size is 1.0; manually type the value or adjust upstream to achieve desired precision.
- Unexpected errors: Ensure 'a' and 'b' are valid numbers (FLOAT) and not None or non-numeric types.
