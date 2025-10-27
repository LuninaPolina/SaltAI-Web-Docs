# Accumulation to List

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts an ACCUMULATION container into a standard list. If the input is a valid accumulation (a dict with an 'accum' key), it returns the contained list; otherwise, it returns an empty list. Safely handles errors and non-standard inputs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationToListNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after building up an ACCUMULATION (e.g., via Accumulate) when you need a plain list for downstream nodes that expect a list rather than the ACCUMULATION wrapper. Common in list-processing workflows where items are collected incrementally and then processed together.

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
<tr><td style="word-wrap: break-word;">accumulation</td><td>True</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">The accumulation object to convert. This should be a structure produced by compatible nodes (e.g., Accumulate or List to Accumulation) with the form {'accum': [...]}.</td><td style="word-wrap: break-word;">{'accum': ['a', 'b', 'c']}</td></tr>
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
<tr><td style="word-wrap: break-word;">list</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The extracted list of items from the accumulation. Preserves the original item order and types.</td><td style="word-wrap: break-word;">['a', 'b', 'c']</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If the input is not a valid accumulation (dict with an 'accum' key), the node returns an empty list.
- The output type is WILDCARD, meaning the list can contain any item types (e.g., text, numbers, images, or mixed).
- This node does not modify the input accumulation; it only reads and returns its items.
- Use 'List to Accumulation' to convert a standard list back into an ACCUMULATION if needed.

## Troubleshooting
- Output is an empty list: Ensure the input is a proper ACCUMULATION object (e.g., created by Accumulate). Passing a plain list or other type will result in [].
- Unexpected item types in output: The node forwards items as-is. Verify upstream nodes added the intended items to the accumulation.
- Downstream node rejects output: Confirm the downstream node accepts a standard list. If it requires an ACCUMULATION, use 'List to Accumulation' instead.
