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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| value| True| FLOAT | The number to be rounded. Accepts a wide range of float values. | 3.14159 |
| operation| True| ['floor', 'ceil', 'round', 'trunc'] | The rounding method to apply. 'round' can use the 'decimals' parameter; others ignore it. | round |
| decimals| True| INT | Number of decimal places for the 'round' operation (ignored for floor, ceil, trunc). Must be between 0 and 10. | 2 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| FLOAT | The rounded number as a float. | 3.14 |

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
