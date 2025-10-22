# For Loop Close (Deprecated)

Completes a simple, counter-based loop started by For Loop Open. It decrements the remaining counter each iteration and continues looping while the counter is greater than zero, passing through and preserving any auxiliary values between iterations. When the loop finishes, it outputs the final carried-forward values.

![Preview](../../images/Logic/Flow Control/SaltForLoopClose.png)

## Usage

Use this node together with For Loop Open to build a basic for-style loop. Connect the flow_control output from For Loop Open to this node’s flow_control input, and wire any values you want to carry across iterations into the optional initial_value inputs (then feed the corresponding outputs back to their sources inside the loop body). Prefer the newer Loop Open/Close nodes for advanced or current workflows, since this pair is deprecated.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| flow_control| True| FLOW_CONTROL | Loop token from For Loop Open that links the open/close pair and controls iteration. | Link from For Loop Open -> flow_control |
| initial_value1| False| WILDCARD | First value to carry through the loop body across iterations (any type). Feed this from the loop body and back to preserve changes. | An INT accumulator or a partial list |
| initial_value2| False| WILDCARD | Second carried value (any type). | A running image tensor or dict |
| initial_value3| False| WILDCARD | Third carried value (any type). | A text string being concatenated |
| initial_value4| False| WILDCARD | Fourth carried value (any type). | A list collecting per-iteration results |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value1| * | Final value of the first carried stream after the loop completes. | Final INT accumulator result |
| value2| * | Final value of the second carried stream after the loop completes. | Final processed image tensor |
| value3| * | Final value of the third carried stream after the loop completes. | Final concatenated string |
| value4| * | Final value of the fourth carried stream after the loop completes. | Final list of collected items |

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for modern workflows.
- Must be paired with For Loop Open; the flow_control input must come directly from it.
- The loop decrements the counter each iteration and continues while remaining > 0.
- Optional initial_value inputs allow any types to be preserved and updated across iterations; wire outputs back into the loop body to carry state.
- Output values reflect the final carried values after all iterations, not per-iteration results.

## Troubleshooting
- Loop does not run: Ensure the remaining value in For Loop Open is greater than 0.
- Values not changing across iterations: Make sure you route each value output (value1..value4) back into the corresponding initial_value input of the nodes inside the loop body.
- Type/shape mismatches: Keep the same data type/structure for a given carried value across iterations.
- No output or errors about missing link: Verify flow_control is connected from For Loop Open to this node.
- Unexpected iteration count: Check any upstream logic that modifies the remaining counter or condition; For Loop Close expects a positive counter and decrements by 1 each iteration.
