# Int Math Operation

Performs basic arithmetic on two integers. Supports addition, subtraction, multiplication, integer division, modulo, and exponentiation. Division and modulo by zero are safely handled by returning 0 and issuing a warning.

<img src="../../../../images/previews/Logic/Logic Utility/SaltIntMathOperation.png" alt="Preview" style="max-width: 800px; width: 100%;" />

## Usage

Use this node whenever you need integer arithmetic in a workflow, such as updating counters, computing indices, generating loop step values, or preparing inputs for comparison/condition nodes. Select the operation and provide two integer operands; the node returns a single integer result.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| INT | First integer operand used in the selected operation. | 10 |
| b| True| INT | Second integer operand used in the selected operation. | 3 |
| operation| True| ['add', 'subtract', 'multiply', 'divide', 'modulo', 'power'] | The mathematical operation to perform on a and b. | divide |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| INT | The integer result of the chosen operation. | 3 |

## Important Notes
- Division uses integer division and returns an integer quotient.
- Division by zero returns 0 (with a warning).
- Modulo by zero returns 0 (with a warning).
- Unsupported operation names return 0 (with a warning).
- Large integers are supported within configured min/max input bounds.

## Troubleshooting
- Result is 0 unexpectedly: Verify the operation name is one of ['add', 'subtract', 'multiply', 'divide', 'modulo', 'power']; unknown operations return 0.
- Division or modulo returns 0: Check if b is 0; the node safeguards by returning 0.
- Unexpected division result: Remember the node performs integer division (no fractional part).
- Overflow or very large results: Ensure inputs are within the allowed integer range for this node.
