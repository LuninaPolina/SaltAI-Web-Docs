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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">First float operand. Used by all operations; for unary operations (sqrt, abs) it is the only value used.</td><td style="word-wrap: break-word;">12.5</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Second float operand. Used for binary operations (add, subtract, multiply, divide, modulo, power). Ignored for unary operations (sqrt, abs).</td><td style="word-wrap: break-word;">3.0</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">Mathematical operation to perform. Options: add, subtract, multiply, divide, modulo, power, sqrt, abs.</td><td style="word-wrap: break-word;">divide</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The computed result of the selected operation. Returns 0.0 for invalid operations or invalid inputs (e.g., division by zero).</td><td style="word-wrap: break-word;">4.1667</td></tr>
</tbody>
</table>
</div>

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
