# Comparison Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs pairwise numeric comparisons and clamping on floats. It can compute min/max, clamp a value within bounds, or evaluate relational comparisons (equal, greater/less, etc.). For comparison operations, it returns the original 'a' when the condition is true (otherwise 0.0) along with a boolean indicating the comparison result.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltComparisonOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to compare two float values or constrain a value to a range. Typical workflows include thresholding (e.g., pass 'a' only if it exceeds 'b'), selecting min/max between two values, or clamping a value into a safe operating range before further processing.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">First numeric input. Used as the primary value for min/max, clamping, and as the left-hand side in comparisons.</td><td style="word-wrap: break-word;">0.75</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Second numeric input. Used as the right-hand side in comparisons and as the counterpart for min/max.</td><td style="word-wrap: break-word;">0.5</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">STRING (enum)</td><td style="word-wrap: break-word;">Operation to perform. Options: min, max, clamp, equal, greater, less, greater_equal, less_equal.</td><td style="word-wrap: break-word;">greater</td></tr>
<tr><td style="word-wrap: break-word;">clamp_min</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Lower bound used only when operation is 'clamp'.</td><td style="word-wrap: break-word;">0.0</td></tr>
<tr><td style="word-wrap: break-word;">clamp_max</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Upper bound used only when operation is 'clamp'.</td><td style="word-wrap: break-word;">1.0</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Numeric result. For min/max: the selected min or max. For clamp: the clamped value. For comparisons: returns 'a' if the condition is true, otherwise 0.0.</td><td style="word-wrap: break-word;">0.75</td></tr>
<tr><td style="word-wrap: break-word;">comparison_result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Boolean result of the comparison. True/False for comparison operations; False for min/max/clamp.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For operation 'equal', float equality uses a tolerance of 1e-9; very close values will be treated as equal.
- For comparison operations (equal/greater/less/greater_equal/less_equal), 'result' is 'a' when the condition is true and 0.0 when false.
- For 'min', 'max', and 'clamp', the boolean output is always False.
- When using 'clamp', ensure clamp_min <= clamp_max to avoid unintended results.
- Input ranges are large floats (approximately ±1e10); extreme values may still be subject to floating-point precision limits.

## Troubleshooting
- Result is 0.0 when using a comparison: The condition evaluated to False. Check 'comparison_result' to confirm. If you want a boolean only, use the boolean output instead of relying on the float.
- Equal does not return True for near-identical values: Values must be within 1e-9. Adjust inputs or consider rounding before comparison if needed.
- Clamp gives unexpected value: Verify that clamp_min <= clamp_max and that 'operation' is set to 'clamp'.
- Boolean output is False for min/max/clamp: This is expected behavior; the boolean output indicates comparison results only.
