# Bool Operation

Evaluates basic boolean logic on two inputs. Supports AND, OR, XOR between a and b, and a unary NOT on a. Returns a single BOOLEAN result; if an unknown operation is selected or an error occurs, the node returns False.

![Preview](../../images/Logic/Logic Utility/SaltBoolOperationNode.png)

## Usage

Use this node to combine boolean conditions or control signals in your workflow. Typical usage includes gating execution paths, aggregating multiple condition results, or inverting a signal. If your inputs are not already BOOLEAN, convert them first with the 'To Bool' node.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| BOOLEAN | First boolean operand. Used in all operations; the operand for NOT when op is 'NOT a'. | True |
| b| True| BOOLEAN | Second boolean operand. Used for AND/OR/XOR; ignored when op is 'NOT a', but still required. | False |
| op| True| ['a AND b', 'a OR b', 'a XOR b', 'NOT a'] | Logical operation to perform on inputs a and b. | a AND b |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The boolean result of the selected logical operation. | False |

## Important Notes
- For 'NOT a', input b is ignored but must still be provided.
- XOR returns True when exactly one of a or b is True (equivalent to a != b).
- Inputs must be BOOLEAN. Use 'To Bool' to convert other types.
- If an unknown operation is provided or an internal error occurs, the node returns False.

## Troubleshooting
- Unexpected False result: Ensure 'op' is exactly one of the provided choices.
- Result not changing as expected: Verify inputs are BOOLEAN and not other types; convert with 'To Bool' if necessary.
- Using 'NOT a' but seeing dependency on b: b is required by the interface but not used in the computation.
- Intermittent errors: Check upstream nodes for non-boolean outputs or missing connections.
