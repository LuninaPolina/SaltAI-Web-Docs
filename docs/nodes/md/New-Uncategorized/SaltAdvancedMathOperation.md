# Advanced Math Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Executes advanced mathematical operations on a single numeric value, with optional use of a second integer for pairwise operations. Supports absolute value, square root, cube root, factorial (on the integer part), greatest common divisor (GCD), and least common multiple (LCM). Safeguards are applied for invalid domains (e.g., sqrt of negative) and excessively large factorials.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAdvancedMathOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need standalone advanced math on a number or pairwise integer operations (GCD/LCM). Typical workflows include preprocessing numeric parameters, deriving values (e.g., magnitudes via abs, roots), or computing integer relationships (GCD/LCM) before passing results to downstream nodes.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Primary input value. Used directly for abs, sqrt, cbrt, and factorial (integer part is used); converted to integer for GCD/LCM.</td><td style="word-wrap: break-word;">9.0</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">SELECT</td><td style="word-wrap: break-word;">The operation to perform. Options: abs, sqrt, cbrt, factorial, gcd, lcm.</td><td style="word-wrap: break-word;">sqrt</td></tr>
<tr><td style="word-wrap: break-word;">second_value</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Secondary integer used only for gcd and lcm. Ignored for other operations. Must be a positive integer (min 1).</td><td style="word-wrap: break-word;">12</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The numeric result of the selected operation. Returns 0.0 if inputs are invalid for the chosen operation.</td><td style="word-wrap: break-word;">3.0</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For factorial, the node uses the integer part of |value| and restricts it to a maximum of 170 to avoid overflow; larger inputs return 0.0.
- Square root requires value >= 0; negative inputs return 0.0.
- For gcd and lcm, both value and second_value are converted to non-negative integers via absolute value and truncation of the decimal part.
- LCM returns 0 if either converted integer is 0.
- The result type is always FLOAT, even for operations that are mathematically integer-valued.
- If an invalid operation or domain error occurs, the node returns 0.0.

## Troubleshooting
- Receiving 0.0 unexpectedly: verify the operation is valid and inputs satisfy domain constraints (e.g., sqrt requires non-negative value; factorial limited to 170).
- GCD/LCM results seem off: remember value is truncated to its integer part and made non-negative before computation; ensure second_value is a positive integer.
- LCM returned 0: this happens if either integer input evaluates to 0 after truncation/abs.
- Factorial returned 0.0: the integer part of |value| exceeded 170; reduce the input.
- Cube root issues with negative values: if an error occurs, the node will return 0.0; try adjusting the input if you consistently see 0.0.
