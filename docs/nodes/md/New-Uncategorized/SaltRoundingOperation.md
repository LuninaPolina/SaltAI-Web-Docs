# Rounding Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs common numeric rounding on a single float. Supports floor (down), ceil (up), round (to nearest with configurable decimal places), and trunc (toward zero). Always outputs a float; errors or unknown operations safely return 0.0.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltRoundingOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need to normalize or discretize a float value before further processing (e.g., preparing scores, thresholds, or UI-friendly numbers). Choose the operation based on your rounding policy: floor/ceil for bounds, round for decimal precision, trunc to drop the fractional part without changing sign.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The number to be rounded. Accepts a wide range of float values.</td><td style="word-wrap: break-word;">3.14159</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['floor', 'ceil', 'round', 'trunc']</td><td style="word-wrap: break-word;">The rounding method to apply. 'round' can use the 'decimals' parameter; others ignore it.</td><td style="word-wrap: break-word;">round</td></tr>
<tr><td style="word-wrap: break-word;">decimals</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of decimal places for the 'round' operation (ignored for floor, ceil, trunc). Must be between 0 and 10.</td><td style="word-wrap: break-word;">2</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The rounded number as a float.</td><td style="word-wrap: break-word;">3.14</td></tr>
</tbody>
</table>
</div>

## Important Notes
- 'decimals' only affects the 'round' operation; it is ignored for 'floor', 'ceil', and 'trunc'.
- Output is always a FLOAT, even when the mathematical result is an integer (e.g., floor(3.9) -> 3.0).
- The 'round' operation follows Python's rounding behavior (ties to even). For example, round(2.5, 0) -> 2.0, round(3.5, 0) -> 4.0.
- If an invalid operation is selected or an error occurs, the node returns 0.0 and logs a warning.
- Configured ranges: value ∈ [-1e10, 1e10], decimals ∈ [0, 10].

## Troubleshooting
- Unexpected 0.0 output: Verify the selected operation is valid and the input value is within the allowed range.
- Decimals seem to have no effect: Ensure 'operation' is set to 'round'; other operations ignore 'decimals'.
- Rounding result differs from expectations on .5 values: Python uses bankers rounding (ties to even). Use 'floor' or 'ceil' if you need directional rounding.
- Need an integer output: Cast the float downstream or use an integer-focused node if your workflow requires INT types.
