# JSON Loop Open

Opens a loop over a JSON array and outputs the current item along with loop state. It evaluates an optional condition to determine whether the loop should proceed or block, and carries auxiliary values through each iteration.

![Preview](../../images/New-Uncategorized/SaltJsonSaltLoopOpen.png)

## Usage

Use this node to iterate over a JSON array item-by-item. Provide the array via json_list, then connect the LOOP output to a JSON Loop Close node (SaltJsonSaltLoopClose). Use current_item to process each element. Optional aux inputs let you carry state across iterations. The Loop Close node advances the index and continues until the list ends or a condition fails.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| json_list| True| STRING | JSON array to iterate over. Accepts a JSON string (e.g., ["a", "b"]) or a list-like value provided by another node. | ["item1", "item2", "item3"] |
| condition| True| STRING | Expression that must evaluate to True for the iteration to proceed. Can reference current_item, current_index, items, index, total_items, and any passed aux values. | current_index < total_items and (current_item.get('active', True) if isinstance(current_item, dict) else True) |
| index_override| False| ANY | Manually override the current index of the JSON loop. If not provided, starts at 0. | 0 |
| aux| False| ANY | Auxiliary data to pass through and update across iterations. | {'running_sum': 0} |
| aux2| False| ANY | Additional auxiliary data slot. | [] |
| aux3| False| ANY | Additional auxiliary data slot. | {'seen': []} |
| aux4| False| ANY | Additional auxiliary data slot. | state-token |
| unique_id| False| UNIQUE_ID | Hidden input managed by the system; identifies this node instance. | Not specified |
| original_id| False| INT | Hidden input used internally to tie loop iterations together. | Not specified |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| LOOP| ANY | Loop state dictionary required by the JSON Loop Close node. Connect this to SaltJsonSaltLoopClose's LOOP input. | {'id': 123, 'items': ['a', 'b'], 'index': 0, 'finished': False, 'total_items': 2, 'last_id': 'node-uid'} |
| current_item| ANY | The current element from the JSON list. Returns None when the loop has finished. | item1 |
| aux| ANY | Auxiliary data carried across iterations. | {'running_sum': 10} |
| aux2| ANY | Auxiliary data carried across iterations. | [] |
| aux3| ANY | Auxiliary data carried across iterations. | {'seen': ['item1']} |
| aux4| ANY | Auxiliary data carried across iterations. | state-token |

## Important Notes
- JSON input must be an array. Provide a valid JSON string (e.g., ["a", "b"]) or a list-like object from another node.
- Connect the LOOP output to a JSON Loop Close node (SaltJsonSaltLoopClose) to advance through items; the Close node increments the index and expands the next iteration.
- The condition is evaluated per iteration. You can reference current_item, current_index, items, index, total_items, and aux values.
- If the condition evaluates to False, the node halts the loop and blocks downstream execution for this branch.
- When the end of the list is reached, current_item becomes None and the loop is marked finished.
- Up to four auxiliary slots (aux, aux2, aux3, aux4) are supported for passing state between iterations.
- index_override lets you jump to a specific index; leave empty to start from 0.
- Errors parsing json_list result in None outputs; ensure your JSON is valid.

## Troubleshooting
- JSON parse error: Ensure json_list is valid JSON (use double quotes for strings) or pass a list object from another node.
- Condition never true: Verify your expression and referenced variable names (e.g., current_item, current_index). Test with a simple condition like True.
- current_item is None unexpectedly: Check index_override and list length; None indicates the index is out of bounds or iteration finished.
- Loop not advancing: Confirm the LOOP output is connected to SaltJsonSaltLoopClose and that the Close node feeds back into the Open node's inputs as required by your graph.
- Aux state not preserved: Ensure aux (and aux2-aux4 if used) are wired consistently from Open to Close and back into the next iteration.
- Execution blocked error: If the condition fails and your environment lacks required execution blocking support, update your ComfyUI to a compatible version.
