# JSON Loop Close

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Closes and advances a JSON-based loop started by JSON Loop Open. It evaluates a condition each cycle, either finishing the loop and returning final auxiliary values or programmatically expanding the graph to run the next iteration. Auxiliary values passed into this node are preserved and forwarded between iterations.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonSaltLoopClose.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node together with JSON Loop Open to iterate over items in a JSON array. Wire the LOOP output from JSON Loop Open into this node’s LOOP input, route any per-iteration state through the aux inputs, and provide a condition (as a string expression) to control whether the loop continues. When the loop is complete (end of array or condition evaluates to False), the FINISHED? output will be True and the node returns the final aux values.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| LOOP| True| * | Loop state object produced by JSON Loop Open. Must be connected from the LOOP output of JSON Loop Open. | Connected from SaltJsonSaltLoopOpen.LOOP |
| condition| True| STRING | A boolean expression (as text) evaluated each iteration to decide whether to continue. It can reference loop variables such as current_item, current_index, and values provided via aux inputs. | current_index < total_items and current_item != "skip" |
| aux| False| * | Primary auxiliary state to carry through iterations (e.g., an accumulator or context object). | {"count": 0} |
| aux2| False| * | Additional auxiliary state slot. | [] |
| aux3| False| * | Additional auxiliary state slot. | {"seen": {}} |
| aux4| False| * | Additional auxiliary state slot. | null |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| FINISHED?| BOOLEAN | True when the loop has finished (end of list or condition evaluates to False). | True |
| aux| * | Final value of the primary auxiliary state after the loop completes. | {"count": 17} |
| aux2| * | Final value of the secondary auxiliary state. | ["kept", "values"] |
| aux3| * | Final value of the tertiary auxiliary state. | {"seen": {"a": 1}} |
| aux4| * | Final value of the quaternary auxiliary state. | null |

## Important Notes
- Connect LOOP from JSON Loop Open directly to this node; do not fabricate the LOOP input.
- The condition is a string expression evaluated against loop variables (e.g., current_item, current_index, total_items) and any aux inputs.
- Iteration proceeds by internally recreating the subgraph between JSON Loop Open and Close; ensure your ComfyUI is up to date to support this execution-inversion mechanism.
- This node does not output current_item; use JSON Loop Open’s current_item output inside the loop body.
- FINISHED? becomes True either when the end of the JSON array is reached or when the condition evaluates to False at close time.
- Aux, aux2, aux3, and aux4 are pass-through state carriers between iterations—connect them from Open to Close to preserve and update state.

## Troubleshooting
- Condition always True and loop never ends: ensure your condition eventually becomes False or that the JSON array is finite; reference current_index/total_items appropriately.
- Loop ends immediately: verify that LOOP is connected from JSON Loop Open and that the condition is not evaluating to False on the first pass.
- Current item unavailable at Close: use the current_item output from JSON Loop Open within the loop body nodes to access the item.
- Graph expansion error about ComfyUI version: update ComfyUI to a version that supports execution inversion/graph expansion used by this loop system.
- Aux state not updating: confirm aux (and aux2-aux4 if used) are wired from Open outputs into this node’s inputs and back into the next iteration as designed.
- JSON parsing errors occur in Open, not Close: ensure JSON Loop Open receives a valid JSON array string (e.g., ["a","b"]).
