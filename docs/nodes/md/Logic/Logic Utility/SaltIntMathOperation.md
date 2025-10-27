# Int Math Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs a basic arithmetic operation on two integers and returns an integer result. Supports addition, subtraction, multiplication, integer division, modulo, and exponentiation. Safely handles divide-by-zero and modulo-by-zero by returning 0.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Logic Utility/SaltIntMathOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node for integer arithmetic in workflows such as counters, loop indices, and control-flow calculations. Select the desired operation and provide two integer operands to produce a single integer output for downstream nodes.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">First integer operand. Accepts a wide range of integer values with step size 1.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Second integer operand. Accepts a wide range of integer values with step size 1.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['add', 'subtract', 'multiply', 'divide', 'modulo', 'power']</td><td style="word-wrap: break-word;">The arithmetic operation to perform on a and b.</td><td style="word-wrap: break-word;">divide</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">The integer result of the selected operation. Uses floor integer division for divide, the remainder for modulo, and integer exponentiation for power.</td><td style="word-wrap: break-word;">3</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Division uses floor integer division (a // b). For negative numbers, the result floors toward negative infinity (e.g., -3 // 2 = -2).
- If b is 0 for divide or modulo, the node returns 0 to avoid errors.
- Large values for exponentiation can lead to extremely large outputs and slow computation; use with care.
- Negative exponents for power will produce non-integer mathematical results in general; this node returns integer outputs, so avoid negative exponents.

## Troubleshooting
- Result is 0 unexpectedly: Verify if divide or modulo by zero occurred; the node returns 0 in these cases.
- Unexpected negative division result: Remember that integer division floors toward negative infinity, not toward zero.
- Computation is slow or result is huge: Reduce base or exponent when using the power operation.
- Output seems incorrect: Confirm the selected operation is one of the supported options and spelled exactly as listed.
