# While Loop Close (Deprecated)

Closes a legacy while-style loop segment. When the condition is true, it triggers another iteration of the nodes between the matching While Loop Open and this node, forwarding and updating up to five loop-carried values. When the condition becomes false, it stops the loop and outputs the final carried values.

![Preview](../../images/Logic/Flow Control/SaltWhileLoopClose.png)

## Usage

Use with While Loop Open (Deprecated). Connect the FLOW_CONTROL output from While Loop Open to this node's flow_control input. Drive the condition input from your logic (e.g., comparisons, counters). Provide up to five initial_value slots as loop-carried variables; wire each iteration’s updated values back into the corresponding inputs of this node so they persist across iterations. When condition evaluates to false, the loop ends and the outputs present the final values.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| flow_control| True| FLOW_CONTROL | Link from the matching While Loop Open node to identify the loop segment. | Connection from While Loop Open: FLOW_CONTROL |
| condition| True| BOOLEAN | Controls whether the loop continues. If true, executes another iteration; if false, loop terminates and outputs final values. | True |
| initial_value0| False| WILDCARD | Loop-carried value slot 0. Provide the current value each iteration; the node outputs the updated value. | 0 |
| initial_value1| False| WILDCARD | Loop-carried value slot 1. | running_text |
| initial_value2| False| WILDCARD | Loop-carried value slot 2. | 3.14 |
| initial_value3| False| WILDCARD | Loop-carried value slot 3. | {'key': 'value'} |
| initial_value4| False| WILDCARD | Loop-carried value slot 4. | [1, 2, 3] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value0| * | Final or per-iteration value for slot 0 when the loop ends or continues. | 10 |
| value1| * | Final or per-iteration value for slot 1. | final_text |
| value2| * | Final or per-iteration value for slot 2. | 6.28 |
| value3| * | Final or per-iteration value for slot 3. | {'accumulated': True} |
| value4| * | Final or per-iteration value for slot 4. | [1, 2, 3, 4] |

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for modern loop workflows.
- Must be paired with While Loop Open (Deprecated); connect its FLOW_CONTROL to this node’s flow_control.
- Supports up to 5 loop-carried values via initial_value0..4 and value0..4.
- If condition is false at evaluation time, no further iteration occurs and the node outputs the provided initial_value slots as-is.
- WILDCARD inputs accept any data type, but you should keep each slot’s type consistent across iterations.
- Hidden system fields (dynprompt, unique_id) are managed by the framework; users should not set them manually.

## Troubleshooting
- Condition never turns false and loop seems to hang: ensure your condition depends on values that change each iteration (e.g., a counter) and that updated values are wired back into this node’s initial_value inputs.
- Outputs don’t change between iterations: confirm that the updated outputs from the body nodes are connected back to the corresponding initial_value inputs on this node.
- Loop doesn’t start: verify that condition is true and that flow_control is connected from the correct While Loop Open node.
- Type or shape mismatches mid-loop: keep each initial_value slot’s data type consistent across iterations to avoid downstream node errors.
- Using new Loop nodes: if you migrated to Loop Open/Close, remove this deprecated pair and rewire to the new nodes to avoid conflicts.
