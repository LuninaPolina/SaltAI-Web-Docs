# List to Accumulation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts an input list (or a single value) into an Accumulation object used by Salt list/accumulation nodes. If the input is already a list, it becomes the accumulation contents; if it’s a single value, it becomes a one-item accumulation. This enables interoperability with nodes that expect the Accumulation type.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltListToAccumulationNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a standard list (or a single value) and need to feed it into the Salt accumulation workflow (e.g., to get items, length, head/tail, or to mutate items). Typical workflow: prepare or fetch a list -> List to Accumulation -> Accumulation utility nodes (Get Item, Set Item, Get Length, etc.).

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
<tr><td style="word-wrap: break-word;">list</td><td>True</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">The input data to convert. Provide a Python list to use its items directly as the accumulation contents, or provide a single value to wrap it as a one-item accumulation.</td><td style="word-wrap: break-word;">[1, 2, 3]</td></tr>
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
<tr><td style="word-wrap: break-word;">accumulation</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">An Accumulation object representing the input as a collection compatible with Salt accumulation nodes.</td><td style="word-wrap: break-word;">{'accum': [1, 2, 3]}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If the input is not a list, it will be wrapped as a single item in the accumulation.
- Passing an empty list produces an empty accumulation; passing None produces an accumulation containing a single None item.
- This node accepts any item types (mixed types are permitted) and produces an Accumulation suitable for other Salt list/accumulation nodes.

## Troubleshooting
- Unexpected single-item accumulation: Ensure the input is a list; non-list inputs are wrapped as a single item.
- Accumulation appears empty: Verify the input was not an empty list; if you intended to keep existing items, check upstream list construction.
- Contains a None item: Passing None creates an accumulation with a None entry. If you want no items, pass an empty list instead.
