# Int Condition

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Compares two integers using a selected relational operation and outputs a boolean result. Supports equality, inequality, and ordering comparisons. Designed for simple numeric condition checks within logic flows.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltIntConditions.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to branch or control flow based on an integer comparison. Typical workflows include loop conditions, threshold checks, or selecting paths when counters or indices meet specific criteria.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| INT | Left-hand integer operand for the comparison. | 5 |
| b| True| INT | Right-hand integer operand for the comparison. | 10 |
| operation| True| ENUM ['==', '!=', '<', '>', '<=', '>='] | Relational operator to apply to a and b. | >= |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The boolean outcome of the specified comparison between a and b. | True |

## Important Notes
- The integer inputs accept a very large range and step of 1; ensure values fit your intended logic.
- Supported operations are limited to: ==, !=, <, >, <=, >=.
- If an invalid operation is provided, the result defaults to false and a warning may be logged.

## Troubleshooting
- Unexpected false result: Verify the chosen operation matches your intention (e.g., use >= instead of > when equality should pass).
- Type mismatch errors: Ensure both inputs are integers; convert from other types before connecting.
- Boundary comparisons fail: Check large integer values for correctness and off-by-one errors in your logic.
