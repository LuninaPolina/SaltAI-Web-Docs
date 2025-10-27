# Accumulation Tail

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Produces the tail of an accumulation by returning all elements except the first. If the input accumulation has zero or one element, it returns an empty accumulation. Designed to work with Salt's accumulation structure.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationTailNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to remove the first element from an accumulated sequence (e.g., during iterative list processing). Typically used after building an accumulation with Accumulate or converting a list with List to Accumulation.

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
<tr><td style="word-wrap: break-word;">accumulation</td><td>True</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">The accumulation to take the tail from. Must be an object with an 'accum' list.</td><td style="word-wrap: break-word;">{'accum': [1, 2, 3]}</td></tr>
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
<tr><td style="word-wrap: break-word;">tail</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The tail portion of the input accumulation as a new accumulation object (same structure), containing all items except the first.</td><td style="word-wrap: break-word;">{'accum': [2, 3]}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The output is declared as WILDCARD but is returned as an accumulation object with the shape {"accum": [...]}.
- If the input accumulation is missing or has 0–1 items, the node returns an empty accumulation {"accum": []}.
- To work with a plain list, use Accumulation to List after this node.
- Ensure the input matches the expected accumulation structure (a dict with key 'accum'). Invalid inputs result in an empty accumulation.

## Troubleshooting
- Output is empty: Confirm the input accumulation has more than one element; otherwise, the tail is empty by design.
- Downstream type mismatch: If a node expects an ACCUMULATION explicitly, connect directly; if a plain list is needed, convert using Accumulation to List.
- Unexpected None or errors in logs: Verify the input is a valid accumulation object (e.g., {'accum': [...]}) and not a raw list or other type.
