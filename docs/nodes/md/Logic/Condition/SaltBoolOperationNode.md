# Bool Operation

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Performs basic boolean logic on two inputs. Supports AND, OR, XOR, and a unary NOT (applied only to input a). Returns a single boolean result based on the selected operation.</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/Logic/Condition/SaltBoolOperationNode.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Use this node to combine or invert boolean conditions produced by other nodes (e.g., comparisons or threshold checks) within logic flows. Select the desired operation to compute a final decision flag that can drive conditional branches or enable/disable subsequent processing.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| BOOLEAN | First boolean input. Used as the primary operand; the only operand for NOT. | True |
| b| True| BOOLEAN | Second boolean input. Used for AND, OR, XOR. Ignored when operation is NOT a. | False |
| op| True| ENUM | Selects which boolean operation to apply to the inputs. | a XOR b |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The computed boolean result of the selected operation. | True |

## Important Notes
- Display name: Bool Operation
- Both inputs a and b are required by the interface, even when using NOT a (b will be ignored in that case).
- XOR is exclusive OR: result is true only when exactly one of a or b is true.
- If an unknown operation string is provided, the node returns False.
- Category: SALT/Logic/Conditions

## Troubleshooting
- Result is always False: Verify the op selection is exactly one of the provided options and that inputs are valid booleans.
- Unexpected result with NOT: Remember NOT only applies to a; b is ignored but must still be connected.
- Type errors or connection issues: Confirm upstream nodes output BOOLEAN, not numbers or strings.
