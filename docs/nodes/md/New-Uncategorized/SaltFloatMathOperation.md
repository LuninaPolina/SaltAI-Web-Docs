# Float Math Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs common mathematical operations on floating-point numbers. Supports binary operations (add, subtract, multiply, divide, modulo, power) and unary operations on the first operand (sqrt, abs). Includes safeguards such as returning 0.0 and logging warnings for invalid cases like division/modulo by zero or square root of a negative number.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltFloatMathOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need simple arithmetic on float values in a workflow. For binary operations, both 'a' and 'b' are used; for unary operations (sqrt, abs), only 'a' is used and 'b' is ignored. Typical usage: compute ratios, scales, offsets, or apply basic transformations before passing results to downstream nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| FLOAT | First float operand. Used by all operations; for unary operations (sqrt, abs) it is the only value used. | 12.5 |
| b| True| FLOAT | Second float operand. Used for binary operations (add, subtract, multiply, divide, modulo, power). Ignored for unary operations (sqrt, abs). | 3.0 |
| operation| True| ENUM | Mathematical operation to perform. Options: add, subtract, multiply, divide, modulo, power, sqrt, abs. | divide |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| FLOAT | The computed result of the selected operation. Returns 0.0 for invalid operations or invalid inputs (e.g., division by zero). | 4.1667 |

## Important Notes
- Unary operations (sqrt, abs) only use input 'a'; input 'b' is ignored.
- Division or modulo by zero returns 0.0 and logs a warning.
- Square root of a negative 'a' returns 0.0 and logs a warning.
- Unknown operation names return 0.0 and log a warning.
- Float input range is constrained to approximately [-1e10, 1e10] with a 0.001 step.

## Troubleshooting
- Result is 0.0 unexpectedly: Verify the operation is valid and inputs are within allowed ranges. Check for divide/modulo by zero or sqrt of a negative value.
- Getting unexpected result for unary operations: Ensure you are setting the intended value in 'a'; 'b' is ignored for sqrt and abs.
- Precision concerns: Results are floating-point and may show rounding behavior; adjust downstream tolerances if needed.
