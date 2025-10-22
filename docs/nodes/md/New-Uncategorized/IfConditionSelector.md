# If

Evaluates a chosen condition between inputs A and B and either forwards one of two inputs (TRUE_IN/FALSE_IN) or returns a boolean result. Supports many built-in comparisons as well as a custom expression mode. Implements lazy evaluation so only the inputs needed for the selected condition are executed.

![Preview](../../images/New-Uncategorized/IfConditionSelector.png)

## Usage

Use this node to branch your workflow based on dynamic conditions. Connect A and/or B as needed, choose a condition, and decide whether to forward connected data (TRUE_IN/FALSE_IN) or just return a boolean. For complex logic, switch condition to CUSTOM and provide an expression using A/B and any available named global variables from Memory Storage nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| condition| True| ENUM | The condition to evaluate between A and B or using a custom expression. Options include equality/inequality, comparisons, identity, membership, bitwise/boolean ops, and CUSTOM. | A == B |
| require_inputs| True| BOOLEAN | If enabled, the node forwards TRUE_IN or FALSE_IN to the output based on the condition result. If disabled, the node outputs a boolean value instead. | True |
| NOT| True| BOOLEAN | Invert the result after evaluation. For booleans this flips True/False; for non-boolean types it applies bitwise inversion. | False |
| custom_expression| True| STRING | Expression used only when condition is CUSTOM. You can reference A/a and B/b and named globals from Memory Storage. Most standard Python-like expressions and built-ins supported by the node pack are allowed. | 2*a == 5*b + 2 |
| A| False| ANY | First input value for the condition or custom expression. Only required if the chosen condition or custom_expression references A. | 3 |
| B| False| ANY | Second input value for the condition or custom expression. Only required if the chosen condition or custom_expression references B. | 3 |
| TRUE_IN| False| ANY | Value to forward if the evaluated condition is True. Used only when require_inputs is enabled. | "Proceed" |
| FALSE_IN| False| ANY | Value to forward if the evaluated condition is False. Used only when require_inputs is enabled. | "Stop" |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| *| ANY | If require_inputs is enabled, forwards TRUE_IN or FALSE_IN. If disabled, returns the boolean result of the condition. | True |

## Important Notes
- Condition options include: A is TRUE, B is TRUE, A is NONE, B is NONE, A == B, A != B, A > B, A >= B, A < B, A <= B, A is B, A is not B, A in B, B in A, A & B, A | B, A ^ B, and CUSTOM.
- Lazy evaluation: Only the inputs referenced by the selected condition (or variables referenced in custom_expression) are executed. When require_inputs is enabled, only the needed branch (TRUE_IN or FALSE_IN) is evaluated and forwarded.
- When condition is CUSTOM, inputs referenced in the expression must be provided (e.g., A or B must not be None if used).
- NOT inverts the final result. For non-boolean types, bitwise NOT is applied, which may not be meaningful for certain types.
- If require_inputs is disabled, TRUE_IN and FALSE_IN are not needed; the node outputs a boolean.
- Membership operations (A in B, B in A) require the right-hand value to be an iterable supporting membership tests.
- Equality uses specialized handling for tensors where applicable; mismatched or unsupported types may cause the condition to evaluate to False.

## Troubleshooting
- Condition set to CUSTOM but custom_expression is disabled: Ensure the condition is set to CUSTOM to enable editing of custom_expression.
- CUSTOM expression uses A or B but they are not connected: Connect the required inputs or remove those references from the expression.
- Getting type errors or unexpected False: Verify that A and B are comparable for the chosen condition (e.g., avoid comparing incompatible types, ensure iterables for membership).
- No output when require_inputs is enabled: Make sure TRUE_IN and FALSE_IN are connected as needed; only the branch matching the condition will be forwarded.
- Unexpected inversion: Check the NOT setting; for non-boolean types inversion applies bitwise NOT, which can change values beyond True/False.
