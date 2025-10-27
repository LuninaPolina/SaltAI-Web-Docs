# Boltz List Combiner

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Combines multiple BOLTZ objects into a single list. Accepts sequences, constraints, templates, properties, or pre-made lists of these, and outputs a flattened list. Inputs are dynamically revealed: each subsequent input appears after the previous one is connected.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzListCombinerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to aggregate multiple BOLTZ components before passing them to prediction or processing nodes that expect a list. Typical workflow: build individual BOLTZ objects (e.g., sequences, constraints, templates, properties) → connect them (or lists of them) into this node → feed the combined list into a Boltz Predict or related node.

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
<tr><td style="word-wrap: break-word;">input_1</td><td>True</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">First BOLTZ object or a list of BOLTZ objects to include. This unlocks access to the next input.</td><td style="word-wrap: break-word;">A single Boltz Sequence object or a list like [sequence_obj, constraint_obj]</td></tr>
<tr><td style="word-wrap: break-word;">input_2</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Additional BOLTZ object or list to merge into the combined list. Appears after input_1 is connected.</td><td style="word-wrap: break-word;">Boltz Constraint object or [template_obj_1, template_obj_2]</td></tr>
<tr><td style="word-wrap: break-word;">input_3 ... input_50</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Further BOLTZ objects or lists to merge. Each input becomes available only after the prior one is connected.</td><td style="word-wrap: break-word;">[property_obj_1, property_obj_2]</td></tr>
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
<tr><td style="word-wrap: break-word;">combined_list</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A single list containing all provided items. If any input was itself a list, its elements are flattened into the result.</td><td style="word-wrap: break-word;">[sequence_obj, constraint_obj, template_obj, property_obj]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Dynamic inputs: input_2 through input_50 are hidden until the previous input is connected.
- At least one input is required; otherwise, the node raises an error.
- Flattening behavior: if an input is a list, its elements are added individually; single objects are appended as-is.
- Only one level of flattening is performed; nested lists inside a provided list remain nested.
- You can mix different BOLTZ object types in the same combined list; ensure downstream nodes support mixed content.
- Inputs that are not connected or are explicitly None are ignored.

## Troubleshooting
- Error: 'At least one input is required' — Connect at least one BOLTZ object or list to input_1.
- Expected more inputs but cannot see them — Connect the previous input first; inputs are revealed sequentially.
- Downstream node rejects the combined output — Check that the downstream node supports mixed object types or the specific types you provided.
- Unexpected nesting in output — Remember only one level is flattened; avoid passing nested lists if you need a fully flat list.
- Items missing from output — Verify the inputs were actually connected and not None; only connected, non-None inputs are processed.
