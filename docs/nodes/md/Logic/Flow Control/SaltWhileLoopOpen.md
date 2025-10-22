# While Loop Open (Deprecated)

Starts a while-style flow-control loop and forwards up to five optional initial values into the loop body. It emits a flow-control token plus the provided initial values, but does not perform any looping by itself.

![Preview](../../images/Logic/Flow Control/SaltWhileLoopOpen.png)

## Usage

Use this node at the beginning of a loop when you need to initialize state and pass data into a while loop. Connect its FLOW_CONTROL output to SaltWhileLoopClose, and drive the loop condition at the Close node. Prefer the newer Loop Open/Close nodes for new graphs.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| condition| True| BOOLEAN | Initial boolean condition. Present for compatibility; the actual loop evaluation happens in SaltWhileLoopClose. | True |
| initial_value0| False| WILDCARD | Optional initial value passed into the loop as value0. | 0 |
| initial_value1| False| WILDCARD | Optional initial value passed into the loop as value1. | start |
| initial_value2| False| WILDCARD | Optional initial value passed into the loop as value2. | 3.14 |
| initial_value3| False| WILDCARD | Optional initial value passed into the loop as value3. | {'count': 0} |
| initial_value4| False| WILDCARD | Optional initial value passed into the loop as value4. | [1, 2, 3] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| FLOW_CONTROL| FLOW_CONTROL | Flow-control token used to link to SaltWhileLoopClose to form a loop. | flow_token |
| value0| WILDCARD | Pass-through of initial_value0. | 0 |
| value1| WILDCARD | Pass-through of initial_value1. | start |
| value2| WILDCARD | Pass-through of initial_value2. | 3.14 |
| value3| WILDCARD | Pass-through of initial_value3. | {'count': 0} |
| value4| WILDCARD | Pass-through of initial_value4. | [1, 2, 3] |

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for new workflows.
- This node does not execute loop iterations on its own; it only initializes and forwards values.
- Must be paired with SaltWhileLoopClose to create a functioning loop.
- The condition input on this node is not used to control iteration here; the effective loop condition is evaluated at SaltWhileLoopClose.
- Supports up to 5 optional initial values (initial_value0 through initial_value4). Unset inputs will output as null/None.

## Troubleshooting
- Loop does not iterate: Ensure FLOW_CONTROL from While Loop Open is connected to the SaltWhileLoopClose flow_control input and that the condition is correctly provided to the Close node.
- Outputs are null: Provide the corresponding initial_value inputs; unset optional inputs pass through as null/None.
- Unexpected behavior with condition: Remember the condition on this node does not drive iteration; set and wire the condition into SaltWhileLoopClose.
- Need more or fewer value sockets: This node is fixed to 5 value channels; consider the newer Loop Open/Close nodes if you need different flexibility.
