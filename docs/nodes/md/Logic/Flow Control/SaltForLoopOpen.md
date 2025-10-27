# For Loop Open (Deprecated)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Opens a simple for-style loop by initializing a loop counter (remaining) and exposing up to four loop-carried values. Internally it prepares a while-style loop structure and passes the counter and initial values forward. This node is deprecated; prefer the newer Loop Open/Loop Close nodes for more robust looping.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Flow Control/SaltForLoopOpen.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of a basic for-style loop. Set 'remaining' to the number of iterations you want. Connect its 'flow_control' output to a matching For Loop Close node. Use the optional initial_value1–initial_value4 to carry state/data through each iteration. The loop will not run if 'remaining' is 0.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| remaining| True| INT | How many iterations to perform. If 0, the loop will not execute. | 5 |
| initial_value1| False| WILDCARD | First loop-carried value (any type) forwarded into the loop. | 0 |
| initial_value2| False| WILDCARD | Second loop-carried value (any type) forwarded into the loop. | start |
| initial_value3| False| WILDCARD | Third loop-carried value (any type) forwarded into the loop. | {'acc': []} |
| initial_value4| False| WILDCARD | Fourth loop-carried value (any type) forwarded into the loop. | 3.14 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| flow_control| FLOW_CONTROL | A loop control token used to pair with For Loop Close. | Connect this to For Loop Close.flow_control |
| remaining| INT | The current remaining-iterations counter (initially the input value). | 5 |
| value1| * | Pass-through of initial_value1 to seed the loop. | 0 |
| value2| * | Pass-through of initial_value2 to seed the loop. | start |
| value3| * | Pass-through of initial_value3 to seed the loop. | {'acc': []} |
| value4| * | Pass-through of initial_value4 to seed the loop. | 3.14 |

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for modern, flexible looping.
- The loop will not execute if 'remaining' is 0 (falsy). Set a positive integer to run iterations.
- Provides up to four loop-carried values (initial_value1–4). Use matching inputs on For Loop Close to preserve/modify state across iterations.
- Must be paired with For Loop Close via the 'flow_control' output; otherwise the loop will not iterate.
- Input constraints for 'remaining': min 0, max 100000, step 1.

## Troubleshooting
- Loop never runs: Ensure 'remaining' > 0. A value of 0 stops execution immediately.
- No iteration occurs: Verify that For Loop Open.flow_control is connected to For Loop Close.flow_control.
- State not preserved: Connect the outputs (value1–value4) from For Loop Open to the corresponding inputs on For Loop Close and ensure For Loop Close returns the updated values back into the loop.
- Type issues: initial_value sockets are wildcard; ensure consistent types across your looped nodes to avoid downstream errors.
- Using newer loop system: If you need more features (conditions, richer data passing), switch to Loop Open/Loop Close nodes.
