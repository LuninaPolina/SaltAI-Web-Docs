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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| json_list| True| STRING | JSON array to iterate over. Can be a JSON string or a pre-parsed list. | ["item1", 2, {"key": "value"}] |
| condition| True| STRING | Expression that must evaluate to True for the loop to execute the next iteration. Has access to loop variables like current_item and current_index. | current_index < total_items and (isinstance(current_item, dict) or True) |
| index_override| False| ANY | Manually set the current 0-based index for the next iteration. Use to skip items or restart. | 3 |
| aux| False| ANY | Auxiliary state/data to carry through the loop. Pass to the matching input on JSON Loop Close to preserve changes. | {'running_total': 0} |
| aux2| False| ANY | Additional auxiliary slot carried through iterations. | ['collected_ids'] |
| aux3| False| ANY | Additional auxiliary slot carried through iterations. | {'flags': []} |
| aux4| False| ANY | Additional auxiliary slot carried through iterations. | None |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| LOOP| ANY | Loop context dictionary required by JSON Loop Close. Contains id, items, index, finished, total_items, last_id, and condition_open when active. | {'id': 123, 'index': 0, 'finished': False, 'total_items': 3} |
| current_item| ANY | The current element from the JSON array for this iteration. Returns None when finished. | {'key': 'value'} |
| aux| ANY | Auxiliary data passed through iterations. | {'running_total': 5} |
| aux2| ANY | Auxiliary data slot 2. | ['collected_ids', 42] |
| aux3| ANY | Auxiliary data slot 3. | {'flags': ['seen']} |
| aux4| ANY | Auxiliary data slot 4. | None |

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
