# For Loop Close (Deprecated)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Closes a simple for-loop created with For Loop Open (Deprecated). It decrements a loop counter each iteration and continues looping while the counter stays greater than zero. Any linked values passed into the optional inputs are carried through and returned after the final iteration.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Flow Control/SaltForLoopClose.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node together with SaltForLoopOpen to perform a fixed-count loop. Connect the flow_control output from SaltForLoopOpen to this node’s flow_control input. Place the processing nodes between the open and close nodes, and feed any per-iteration state through the optional initial_value inputs so it is preserved and returned after the loop completes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| flow_control| True| FLOW_CONTROL | Flow control link from SaltForLoopOpen. Establishes the loop context and provides the internal loop counter reference. | Link from SaltForLoopOpen.flow_control |
| initial_value1| False| WILDCARD | Optional per-iteration value to carry through the loop and return at the end (slot 1). | any data type (e.g., integer 0, string "state", list, tensor, etc.) |
| initial_value2| False| WILDCARD | Optional per-iteration value to carry through the loop and return at the end (slot 2). | any data type |
| initial_value3| False| WILDCARD | Optional per-iteration value to carry through the loop and return at the end (slot 3). | any data type |
| initial_value4| False| WILDCARD | Optional per-iteration value to carry through the loop and return at the end (slot 4). | any data type |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value1| * | Final carried value from slot 1 after the loop completes. | final aggregated integer |
| value2| * | Final carried value from slot 2 after the loop completes. | final list or object |
| value3| * | Final carried value from slot 3 after the loop completes. | final tensor/data |
| value4| * | Final carried value from slot 4 after the loop completes. | final string/state |

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for modern, flexible loop control.
- Must be paired with SaltForLoopOpen. The flow_control input must come directly from the corresponding For Loop Open (Deprecated) node.
- Loop behavior: decrements the loop counter each iteration and continues while the counter > 0; stops when it reaches 0.
- Optional initial_value inputs are pass-through state holders for data you want to persist and return after the loop finishes.
- Raw link requirement: flow_control and optional values are expected to be connected from other nodes (not set as literal values).
- Internally relies on other nodes (e.g., integer math and comparisons) to compute the loop condition; ensure the related node pack is available if you customize or inspect the expanded graph.

## Troubleshooting
- Loop does not execute: Ensure the remaining count provided to SaltForLoopOpen is greater than 0 and that flow_control is connected correctly.
- Loop never terminates: Verify the loop counter wiring is intact and not overridden; SaltForLoopOpen should provide the initial count.
- Missing or None outputs: Confirm that your processing nodes correctly feed back into the initial_value inputs so state is preserved across iterations.
- Node errors about missing operations: Install/update the Salt node pack to ensure supporting nodes (e.g., integer math/conditions) are available.
- Unexpected data type issues: Keep the same type flowing through a given initial_value slot across iterations to avoid downstream incompatibilities.
