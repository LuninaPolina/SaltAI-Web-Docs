# To Bool

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts any incoming value to a boolean. Special handling is applied for tensors: all-zero tensors become False; any other tensor becomes True. An optional invert flag flips the final result.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Logic Utility/SaltToBoolNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to branch logic or drive conditions from values of any type. Place it before boolean-only logic nodes, or to normalize mixed-type signals (numbers, strings, lists, tensors) into a boolean for If/condition flows.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Any value to be converted to a boolean. Typical Python truthiness rules apply for non-tensors; tensors are treated as True unless all elements are zero.</td><td style="word-wrap: break-word;">0, "", [1,2,3], None, tensor([...])</td></tr>
<tr><td style="word-wrap: break-word;">invert</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If True, the computed boolean result is inverted.</td><td style="word-wrap: break-word;">False</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">The boolean conversion of the input, optionally inverted.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Tensor handling**: A tensor is considered False only if all its values are zero; otherwise it is True.
- **General conversion**: For non-tensor values, standard truthiness rules are used (e.g., 0, empty string, empty list, and None become False; non-empty or non-zero values become True).
- **Fallback behavior**: If a value cannot be converted using normal truthiness, the node defaults the result to True.
- **Invert**: Setting invert to True flips the final result.
- **Error handling**: On internal errors, the node outputs False.

## Troubleshooting
- **Unexpected True for unusual objects**: Some custom or non-standard values may default to True if they don't convert cleanly. Wrap or pre-process the value before conversion if you need stricter behavior.
- **Tensor returned False unexpectedly**: Verify the tensor is not entirely zeros. Any non-zero element should yield True.
- **Always getting False**: Ensure the input is actually provided and not None or empty, and that there are no upstream errors.
- **Invert seems wrong**: Remember invert applies after conversion. First confirm the un-inverted result, then apply invert if needed.
