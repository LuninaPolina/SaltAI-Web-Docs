# Logarithmic Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs logarithmic and exponential operations on a single numeric value. Supports custom-base logarithm, natural log, base-10 and base-2 logs, as well as e^x and 2^x. The node validates inputs for domain constraints (e.g., value > 0 for logarithms and valid base for custom logs) and returns 0.0 with a warning if inputs are invalid.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltLogarithmicOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to transform values using logarithms or exponentials, such as compressing large ranges (logs) or expanding values (exp). It fits into workflows where numeric parameter scaling, normalization, or mathematical modulation is required before feeding values to other nodes.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The primary numeric input. For logarithmic operations (log, ln, log10, log2), value must be greater than 0. For exponential operations (exp, exp2), this is the exponent.</td><td style="word-wrap: break-word;">8.0</td></tr>
<tr><td style="word-wrap: break-word;">base</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Base for the custom logarithm operation ('log'). Must be > 0 and not equal to 1. This input is ignored for ln, log10, log2, exp, and exp2.</td><td style="word-wrap: break-word;">2.0</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">one of ['log', 'ln', 'log10', 'log2', 'exp', 'exp2']</td><td style="word-wrap: break-word;">Selects which operation to perform: log (custom base), ln (natural log), log10, log2, exp (e^value), or exp2 (2^value).</td><td style="word-wrap: break-word;">log2</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The computed result of the selected logarithmic or exponential operation. Returns 0.0 when inputs are invalid or an error occurs.</td><td style="word-wrap: break-word;">3.0</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Base is only used when operation is 'log'. For all other operations, 'base' is ignored.
- Logarithm domain rules: value must be > 0. For 'log', base must be > 0 and != 1.
- UI constraints set value and base minimum to 0.001; negative values are not permitted via the UI.
- Very large positive values for exp/exp2 may overflow; in such cases the node returns 0.0 due to error handling.
- On invalid inputs or unknown operation, the node returns 0.0 and logs a warning.
- Category: SALT/Utility/Math

## Troubleshooting
- Result is 0.0 for a logarithm: Ensure 'value' > 0. For 'log', also ensure 'base' > 0 and not equal to 1.
- Result is 0.0 for exp/exp2: The value may be too large and caused an overflow; reduce 'value' magnitude.
- Unexpectedly seeing 0.0 with 'log10' or 'log2': Check that 'value' > 0; zero or negative values are invalid for logarithms.
- Changing 'base' has no effect: This is expected unless operation is 'log'. Switch to 'log' to use a custom base.
- Precision issues: Inputs step at 0.001. If you need finer control, consider scaling inputs before/after this node.
