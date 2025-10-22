# Int Condition

Evaluates a comparison between two integers and returns a boolean result. Supports standard comparison operators (==, !=, <, >, <=, >=). Designed for use in logic branches and flow control where integer-based decisions are required.

![Preview](../../images/Logic/Condition/SaltIntConditions.png)

## Usage

Use this node whenever you need to compare two integer values and route execution or set flags based on the result. Common in loop conditions, counters, index checks, and threshold testing. Connect integer-producing nodes to inputs a and b, choose the operation, and feed the boolean output into conditional/flow-control nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| INT | Left-hand integer operand for the comparison. Accepts a wide integer range. | 5 |
| b| True| INT | Right-hand integer operand for the comparison. Accepts a wide integer range. | 3 |
| operation| True| ENUM ['==', '!=', '<', '>', '<=', '>='] | The comparison operator to apply between a and b. | > |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | True if the comparison a [operation] b is satisfied; otherwise False. | True |

## Important Notes
- Display name is 'Int Condition'.
- Category: SALT/Logic/Conditions.
- Only integer inputs are accepted; use appropriate conversion nodes if you have floats or strings.
- If an unknown operation is provided, the node returns False.
- On internal errors, the node returns False.

## Troubleshooting
- Result is always False: Verify the 'operation' is one of ['==', '!=', '<', '>', '<=', '>='] and that both inputs are integers.
- Unexpected comparison outcome: Check operand ordering (a vs b) and ensure values are what you expect at runtime.
- Cannot connect inputs: Make sure upstream nodes output INT; insert conversion nodes if necessary.
- Out-of-range values: Although very large integers are supported, ensure UI sliders or sources provide the intended values.
