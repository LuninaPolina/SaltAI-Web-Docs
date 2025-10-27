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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| FLOAT | First numeric input. Used as the primary value for min/max, clamping, and as the left-hand side in comparisons. | 0.75 |
| b| True| FLOAT | Second numeric input. Used as the right-hand side in comparisons and as the counterpart for min/max. | 0.5 |
| operation| True| STRING (enum) | Operation to perform. Options: min, max, clamp, equal, greater, less, greater_equal, less_equal. | greater |
| clamp_min| True| FLOAT | Lower bound used only when operation is 'clamp'. | 0.0 |
| clamp_max| True| FLOAT | Upper bound used only when operation is 'clamp'. | 1.0 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| FLOAT | Numeric result. For min/max: the selected min or max. For clamp: the clamped value. For comparisons: returns 'a' if the condition is true, otherwise 0.0. | 0.75 |
| comparison_result| BOOLEAN | Boolean result of the comparison. True/False for comparison operations; False for min/max/clamp. | True |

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
