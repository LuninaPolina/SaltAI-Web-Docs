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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| FLOAT | First float operand to compare. Value must be within the allowed range. | 3.14 |
| b| True| FLOAT | Second float operand to compare against 'a'. Value must be within the allowed range. | 2.0 |
| operation| True| ['==', '!=', '<', '>', '<=', '>='] | Relational operator to apply between 'a' and 'b'. | >= |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | True if the comparison between 'a' and 'b' using the chosen operation evaluates to true; otherwise False. | True |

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
