# Accumulation Set Item

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Updates a specific element inside an ACCUMULATION at the given index. If the index is valid, the value is written in place and the updated accumulation is returned; if not, the original accumulation is returned unchanged.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationSetItemNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to modify or overwrite an item inside an ACCUMULATION (a list-like collection used across SALT logic nodes). It fits into workflows that build or edit lists incrementally, often alongside nodes like Accumulation Get Item, Get Length, Head/Tail, and To/From List.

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
<tr><td style="word-wrap: break-word;">accumulation</td><td>True</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">The target accumulation object that contains an internal list under the 'accum' key.</td><td style="word-wrap: break-word;">{'accum': ['a', 'b', 'c']}</td></tr>
<tr><td style="word-wrap: break-word;">index</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Zero-based position of the item to set. Must be within the bounds of the accumulation.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The new value to store at the specified index. Can be any type supported by your accumulation's usage (text, number, image reference, etc.).</td><td style="word-wrap: break-word;">new_value</td></tr>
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
<tr><td style="word-wrap: break-word;">accumulation</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">The same accumulation object with the item at the given index updated (if successful).</td><td style="word-wrap: break-word;">{'accum': ['a', 'new_value', 'c']}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node modifies the accumulation in place; downstream nodes will see the updated value.
- If the index is out of range or the accumulation is malformed (missing 'accum'), the node returns the original accumulation unchanged.
- The value input is WILDCARD; ensure the new value's type is compatible with how the accumulation will be used later.
- Indices are zero-based.

## Troubleshooting
- Item does not change: Verify the index is within 0 and length-1 of the accumulation. Use Accumulation Get Length to confirm.
- Unexpected errors or no update: Ensure the input is a valid ACCUMULATION (a dict-like object with an 'accum' list).
- Downstream node errors: Check that the new value's type is acceptable for downstream processing, since this node accepts any type for 'value'.
