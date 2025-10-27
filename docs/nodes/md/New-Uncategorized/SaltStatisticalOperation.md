# Statistical Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Computes a single statistical metric from a comma-separated list of numbers. Supports mean, median, mode, standard deviation (population), variance (population), sum, product, and count. Returns 0.0 on parse errors, empty input, or unknown operation.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltStatisticalOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to quickly derive a basic statistic from a simple text list of numbers in workflows that need summary metrics. Typical flow: provide a comma-separated list (e.g., from user input or a prior formatting step), choose an operation (mean, median, etc.), and pass the resulting single numeric value to downstream nodes (e.g., thresholds, UI display, or further math).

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
<tr><td style="word-wrap: break-word;">values</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of numeric values. Whitespace is allowed. Each item is parsed as a float.</td><td style="word-wrap: break-word;">"1, 2.5, 3, 4.75, 5"</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['mean','median','mode','std','variance','sum','product','count']</td><td style="word-wrap: break-word;">Statistic to compute over the parsed list.</td><td style="word-wrap: break-word;">"median"</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">The computed statistic as a single numeric value.</td><td style="word-wrap: break-word;">3.0</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Inputs must be a comma-separated string of numbers; any non-numeric token causes the node to return 0.0.
- Empty or whitespace-only input results in 0.0.
- Standard deviation and variance are computed as population metrics (dividing by N), not sample metrics (N-1).
- Mode returns a single most frequent value; for ties, it returns the first most-common value encountered.
- Product multiplies all numbers with an initial value of 1; large magnitudes can overflow to Infinity in some runtimes.
- Count reflects the number of successfully parsed values. Output type is FLOAT, even when the conceptual result is an integer (e.g., count).
- Whitespace is ignored around values; only commas are recognized as separators (locale-specific decimal commas are not supported).

## Troubleshooting
- Result is 0.0: Ensure all items in 'values' are valid numbers and separated by commas (e.g., "1,2,3"). Remove any stray characters or empty entries like trailing commas.
- Unexpected mode: If multiple values share the highest frequency, only one value is returned. Preprocess your data if you need multimode handling.
- STD/variance mismatch with expectations: This node uses population formulas (divide by N). If you need sample statistics, precompute externally or adjust values accordingly.
- Product seems too large or Infinity: Scale inputs or switch to sum/mean to avoid overflow in very large or long lists.
- Count appears as a float: The node always outputs FLOAT; convert downstream if an integer type is strictly required.
- Parsing issues with locales: Use a dot as decimal separator and commas only as list separators (e.g., "1.5,2.75").
