# JSON Loop Open

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Iterates over a JSON array and exposes the current item for each iteration. Provides a loop context object (LOOP) to pair with JSON Loop Close and supports conditional execution, manual index override, and auxiliary state passing across iterations.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonSaltLoopOpen.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to process each element of a JSON array in a loop. Connect the LOOP output to a JSON Loop Close node (SaltJsonSaltLoopClose). Use current_item as the per-iteration payload and pass any auxiliary state via aux/aux2/aux3/aux4 to preserve and evolve data across iterations.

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
<tr><td style="word-wrap: break-word;">json_list</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array to iterate over. Can be a JSON string or a pre-parsed list.</td><td style="word-wrap: break-word;">["item1", 2, {"key": "value"}]</td></tr>
<tr><td style="word-wrap: break-word;">condition</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Expression that must evaluate to True for the loop to execute the next iteration. Has access to loop variables like current_item and current_index.</td><td style="word-wrap: break-word;">current_index < total_items and (isinstance(current_item, dict) or True)</td></tr>
<tr><td style="word-wrap: break-word;">index_override</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Manually set the current 0-based index for the next iteration. Use to skip items or restart.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">aux</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Auxiliary state/data to carry through the loop. Pass to the matching input on JSON Loop Close to preserve changes.</td><td style="word-wrap: break-word;">{'running_total': 0}</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Additional auxiliary slot carried through iterations.</td><td style="word-wrap: break-word;">['collected_ids']</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Additional auxiliary slot carried through iterations.</td><td style="word-wrap: break-word;">{'flags': []}</td></tr>
<tr><td style="word-wrap: break-word;">aux4</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Additional auxiliary slot carried through iterations.</td><td style="word-wrap: break-word;"></td></tr>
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
<tr><td style="word-wrap: break-word;">LOOP</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Loop context dictionary required by JSON Loop Close. Contains id, items, index, finished, total_items, last_id, and condition_open when active.</td><td style="word-wrap: break-word;">{'id': 123, 'index': 0, 'finished': False, 'total_items': 3}</td></tr>
<tr><td style="word-wrap: break-word;">current_item</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">The current element from the JSON array for this iteration. Returns None when finished.</td><td style="word-wrap: break-word;">{'key': 'value'}</td></tr>
<tr><td style="word-wrap: break-word;">aux</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Auxiliary data passed through iterations.</td><td style="word-wrap: break-word;">{'running_total': 5}</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Auxiliary data slot 2.</td><td style="word-wrap: break-word;">['collected_ids', 42]</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Auxiliary data slot 3.</td><td style="word-wrap: break-word;">{'flags': ['seen']}</td></tr>
<tr><td style="word-wrap: break-word;">aux4</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Auxiliary data slot 4.</td><td style="word-wrap: break-word;"></td></tr>
</tbody>
</table>
</div>

## Important Notes
- Condition can reference loop variables: current_item and current_index, plus total_items and other provided variables.
- If condition is empty, it is treated as True.
- Iteration stops when index >= total_items; on finish, current_item is None and LOOP.finished is True.
- Use index_override to control the next index (0-based).
- Must be paired with SaltJsonSaltLoopClose; connect LOOP output to the Close node.
- Aux, aux2, aux3, and aux4 are preserved across iterations when wired through the Close node.
- If condition evaluates to False before any iteration, execution is blocked and requires an updated ComfyUI that supports execution inversion.

## Troubleshooting
- JSON parse error: Ensure json_list is a valid JSON array string or a Python list. Example: ["a", 1, {"ok": true}].
- Non-list input: The node expects a list; objects or scalars will cause errors. Wrap data in an array.
- Condition errors: If your expression references undefined variables, it may evaluate to False or error out. Use current_item, current_index, and total_items safely.
- Loop never runs: Verify condition resolves to True for the first item and that json_list is not empty.
- Index issues: index_override is 0-based. Setting it beyond the last index will immediately finish the loop.
- Execution blocked warning: If you see a message about needing to update ComfyUI, upgrade to a version that supports ExecutionBlocker.
