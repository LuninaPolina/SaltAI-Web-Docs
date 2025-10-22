# To Bool

Converts an incoming value to a boolean (True/False). Special handling is applied for tensors: a tensor is False only if both its max and min are zero (all elements are zero), otherwise True. An optional invert flag flips the result after evaluation.

![Preview](../../images/Logic/Logic Utility/SaltToBoolNode.png)

## Usage

Use this node when you need to branch logic or gate execution based on whether a value is considered truthy. Common in workflows where values may be numbers, strings, tensors, or other types and you need a consistent boolean output for conditions, switches, or flow control.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| value| True| WILDCARD | Any input type to be interpreted as a boolean. For tensors, the node returns False only if all elements are zero; otherwise True. For non-tensor types, standard truthiness rules are used. | 0, 1, "", "text", None, tensor([0, 0, 0]), tensor([0, 1, 0]) |
| invert| False| BOOLEAN | If True, the computed boolean result is inverted. | False |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The boolean interpretation of the input value (optionally inverted). | True |

## Important Notes
- Strings are evaluated by Python truthiness: any non-empty string (including "False") results in True; an empty string results in False.
- None evaluates to False.
- Tensor inputs: the result is False only if both max and min of the tensor are 0 (i.e., all elements are zero). Any non-zero element makes it True.
- If a non-tensor value cannot be converted cleanly to bool, the node defaults to True (unless an unexpected error occurs, in which case it returns False).
- Set invert to True to flip the final boolean result.
- Category: SALT/Logic/Conditions

## Troubleshooting
- Unexpected True for a non-empty string like "False": This is expected; any non-empty string is considered True in Python. Use a string comparison node if you need semantic checks.
- Tensor returns True when it contains any non-zero values: This is expected. To check for exact equality, use comparison/condition nodes.
- Got False from an uncommon or custom object: An internal exception may have occurred. Ensure the object implements truthiness or convert it to a simpler type before input.
- Result seems inverted: Verify the invert input is set as intended (False by default).
