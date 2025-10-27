# Trigonometric Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Applies common trigonometric and inverse trigonometric functions to a numeric input. Supports both degrees and radians, with optional automatic conversion. Includes domain checks for inverse functions and returns a single floating-point result.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltTrigonometricOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need trigonometric calculations inside a workflow, e.g., converting angles to sines/cosines, computing tangents, or retrieving angles from ratios via inverse functions. Set use_degrees to match your angle unit preference: degrees for typical UX-facing inputs, radians for math/geometry pipelines. Inverse functions can return results in degrees when requested.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The input number. Interpreted as an angle for sin/cos/tan (degrees if use_degrees is true, otherwise radians). For asin/acos/atan, this is the ratio or numeric input to the inverse function.</td><td style="word-wrap: break-word;">30.0</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">The trigonometric operation to perform.</td><td style="word-wrap: break-word;">sin</td></tr>
<tr><td style="word-wrap: break-word;">use_degrees</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, angle inputs for sin/cos/tan are in degrees, and results of inverse functions (asin/acos/atan) are returned in degrees. If false, radians are used/returned.</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The numeric result of the selected trigonometric operation.</td><td style="word-wrap: break-word;">0.5</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For sin, cos, tan: when use_degrees is true, the input value is treated as degrees; when false, it is treated as radians.
- For asin and acos: the valid input domain is [-1, 1]. Out-of-range inputs return 0.0.
- When use_degrees is true, results of asin/acos/atan are returned in degrees; otherwise they are in radians.
- Extreme inputs to tan (e.g., near odd multiples of 90 degrees or π/2 radians) can produce very large magnitudes.
- If an unknown operation is selected or an error occurs, the node returns 0.0.

## Troubleshooting
- Result is 0.0 unexpectedly: Ensure the selected operation is one of sin, cos, tan, asin, acos, atan, sinh, cosh, tanh.
- Result is 0.0 for asin/acos: Verify the input is within [-1, 1].
- Unexpected magnitude for tan: Check for inputs near 90°, 270° (or π/2, 3π/2) and confirm the correct unit setting via use_degrees.
- Units look incorrect: Toggle use_degrees to match your intended input/output units (degrees vs radians).
