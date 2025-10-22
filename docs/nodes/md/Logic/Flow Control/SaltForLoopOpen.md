# For Loop Open (Deprecated)

Initializes a simple for-style loop that runs a fixed number of iterations when paired with SaltForLoopClose. It outputs a flow-control handle, the current remaining iteration count, and up to four user-defined values that persist across iterations. This node is deprecated in favor of the newer Loop Open/Close nodes.

![Preview](../../images/Logic/Flow Control/SaltForLoopOpen.png)

## Usage

Use SaltForLoopOpen together with SaltForLoopClose to repeat a section of your graph a specified number of times. Set 'remaining' to the desired iteration count, connect the 'flow_control' output to SaltForLoopClose, and wire any state you need to preserve via the value outputs back into the corresponding inputs on SaltForLoopClose. The loop decrements the remaining count each iteration until it reaches zero.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| remaining| True| INT | Total number of iterations to execute. If 0, the loop does not run. | 5 |
| initial_value1| False| WILDCARD | Initial loop-carried value 1. Use to pass any data you want to preserve/update each iteration. | "seed" or 123 or an image tensor |
| initial_value2| False| WILDCARD | Initial loop-carried value 2. | {"count": 0} |
| initial_value3| False| WILDCARD | Initial loop-carried value 3. | True |
| initial_value4| False| WILDCARD | Initial loop-carried value 4. | "accumulator" |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| flow_control| FLOW_CONTROL | Flow-control signal that must connect to SaltForLoopClose to form the loop. | Connect to SaltForLoopClose.flow_control |
| remaining| INT | The current remaining iteration count for this loop cycle. Decrements each iteration when used with SaltForLoopClose until it reaches zero. | 4 |
| value1| * | Loop-carried value 1 for this iteration. | "seed" or updated data |
| value2| * | Loop-carried value 2 for this iteration. | {"count": 1} |
| value3| * | Loop-carried value 3 for this iteration. | False |
| value4| * | Loop-carried value 4 for this iteration. | "accumulator+" |

## Important Notes
- Note: This node is deprecated. Prefer using Loop Open and Loop Close for more flexible and robust looping.
- Note: The loop only runs if 'remaining' > 0. A value of 0 yields no iterations.
- Note: The value outputs are generic (wildcard) and can carry any data type, but you should connect them consistently to SaltForLoopClose to preserve state.
- Note: Always pair SaltForLoopOpen with SaltForLoopClose; using one without the other will not create a functioning loop.
- Note: Keep iteration counts reasonable to avoid heavy graph expansion and long execution times.

## Troubleshooting
- Issue: Loop never starts. How to resolve it: Ensure 'remaining' is a positive integer (> 0) and that SaltForLoopOpen.flow_control is connected to SaltForLoopClose.
- Issue: State values not updating across iterations. How to fix this problem: Make sure you wire each value output from SaltForLoopOpen to the corresponding input on SaltForLoopClose, and route the updated outputs from SaltForLoopClose back into subsequent nodes as needed.
- Issue: Unexpected data type issues. How to resolve it: Wildcard sockets accept any type, but keep the same types consistently across iterations and matching value indices.
- Issue: Performance is slow with large iteration counts. How to fix this problem: Reduce 'remaining' or migrate to the newer Loop Open/Close nodes which offer more control and efficiency.
