# JSON Loop Close

Completes and advances a JSON-based loop started by JSON Loop Open. It evaluates a condition to determine whether to continue iterating the JSON array or finish the loop, and passes auxiliary state between iterations. When the loop ends (all items processed or condition fails), it outputs FINISHED? = True along with the final auxiliary values.

![Preview](../../images/New-Uncategorized/SaltJsonSaltLoopClose.png)

## Usage

Use this node together with JSON Loop Open to iterate over a JSON array. Connect the LOOP output of JSON Loop Open to the LOOP input here. Use the condition to control whether the loop continues. Any auxiliary values you pass into this node are preserved across iterations and returned when the loop is finished. FINISHED? will become True when the loop completes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| LOOP| True| WILDCARD | Loop state from JSON Loop Open. This establishes the loop context and current position. | Output from JSON Loop Open's LOOP socket |
| condition| True| STRING | Expression that must evaluate to True for the loop to continue. If it evaluates to False, the loop stops and FINISHED? becomes True. | current_index < total_items and some_flag == True |
| aux| False| WILDCARD | Primary auxiliary data to carry through each iteration. Returned when the loop finishes. | {"accumulator": []} |
| aux2| False| WILDCARD | Additional auxiliary slot passed between iterations. | 42 |
| aux3| False| WILDCARD | Additional auxiliary slot passed between iterations. | ["state1", "state2"] |
| aux4| False| WILDCARD | Additional auxiliary slot passed between iterations. | true |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| FINISHED?| BOOLEAN | True when the loop is finished (all items processed or condition evaluates to False). While the loop is continuing, this output participates in the recursive expansion and will not be a final True. | True |
| aux| WILDCARD | Final value of the aux input after the loop completes. | {"accumulator": ["a", "b", "c"]} |
| aux2| WILDCARD | Final value of aux2 after the loop completes. | 100 |
| aux3| WILDCARD | Final value of aux3 after the loop completes. | ["final", "states"] |
| aux4| WILDCARD | Final value of aux4 after the loop completes. | false |

## Important Notes
- This node must be paired with JSON Loop Open. Connect JSON Loop Open's LOOP output to this node's LOOP input.
- The loop advances one item per iteration and stops when all items are processed or when the condition evaluates to False.
- The condition is a string expression evaluated against loop variables (e.g., current_index, total_items) and any provided auxiliary inputs.
- FINISHED? outputs True only once the loop ends. While iterating, the node expands the graph to perform the next iteration.
- Aux, aux2, aux3, and aux4 are optional pass-through state slots preserved between iterations and returned at completion.
- Requires a ComfyUI version that supports execution inversion/graph expansion (updated ComfyUI).

## Troubleshooting
- FINISHED? never becomes True: Verify the condition eventually evaluates to False or that the JSON list is finite. Check that LOOP is connected from JSON Loop Open.
- Loop stops immediately: Ensure the condition evaluates to True for the first iteration and that JSON Loop Open produced a non-empty list.
- Aux state not preserved: Make sure you connect the corresponding aux outputs from JSON Loop Open to this node and feed them back consistently between iterations.
- Graph fails to expand or errors about execution inversion: Update ComfyUI to a version that supports dynamic graph expansion.
- Condition errors or unexpected behavior: Review the expression and available variables (e.g., current_index, total_items, and your aux fields). Make sure it returns a boolean.
