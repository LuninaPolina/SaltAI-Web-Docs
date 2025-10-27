# Accumulation Get Length

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Returns the number of items stored inside an Accumulation. If the input is not a valid Accumulation or is missing its internal list, the node safely returns 0.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationGetLengthNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to determine how many elements have been collected in an Accumulation, for example before iterating, branching logic based on size, or validating that upstream collection steps worked. Typically used after nodes like Accumulate or List to Accumulation.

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
<tr><td style="word-wrap: break-word;">accumulation</td><td>True</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">The Accumulation object to inspect. Must be a valid Accumulation (a structure with an internal list of items).</td><td style="word-wrap: break-word;">{'accum': ['item1', 'item2', 'item3']}</td></tr>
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
<tr><td style="word-wrap: break-word;">length</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">The number of items contained in the provided Accumulation.</td><td style="word-wrap: break-word;">3</td></tr>
</tbody>
</table>
</div>

## Important Notes
- If the input is not a valid Accumulation or lacks the internal list, the node returns 0.
- This node is read-only; it does not modify the Accumulation.
- To use with regular lists, first convert them with List to Accumulation.

## Troubleshooting
- Length is 0 unexpectedly: Ensure the input is a proper Accumulation produced by nodes like Accumulate or List to Accumulation.
- Connected a plain list and got 0: Convert the list using List to Accumulation before this node.
- Intermittent 0 with dynamic data: Confirm that upstream nodes populate the Accumulation before this node executes.
