# Bool Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs basic boolean logic on two boolean inputs. Supports AND, OR, XOR, and a unary NOT on the first input. If an unknown operation is selected or an error occurs, the node returns False.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltBoolOperationNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to combine or invert boolean conditions in logic flows. Typical usage includes aggregating results from condition or conversion nodes (e.g., after converting values to booleans) to control execution paths based on complex logical rules.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| BOOLEAN | First boolean input used in all operations. When using NOT a, only this input is evaluated. | True |
| b| True| BOOLEAN | Second boolean input used for AND, OR, and XOR operations. Ignored when the operation is NOT a. | False |
| op| True| select | The boolean operation to apply. Options: a AND b, a OR b, a XOR b, NOT a. | a XOR b |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The evaluated boolean result of the selected operation. | True |

## Important Notes
- For the NOT a operation, input b is ignored but still required by the interface.
- XOR performs a logical exclusive OR on the two boolean inputs.
- If inputs are not booleans, convert them first (e.g., with a boolean conversion node) to avoid unexpected results.
- On unknown operations or internal errors, the node returns False.

## Troubleshooting
- If result is always False, verify that the selected operation is valid and inputs are proper booleans.
- If b seems to have no effect, ensure the operation is not set to NOT a (which ignores b).
- If inputs originate from non-boolean nodes, add a conversion step to BOOLEAN to prevent implicit casting issues.
