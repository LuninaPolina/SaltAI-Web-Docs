# If

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates a condition between inputs A and B and either forwards one of two inputs (TRUE_IN/FALSE_IN) or returns a boolean result. Supports a rich set of comparisons plus a customizable expression mode. Uses lazy evaluation so only the inputs needed for the chosen condition are computed.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/IfConditionSelector.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to branch logic in a graph. Choose a condition (e.g., equality, comparison, membership, bitwise/boolean, or a custom expression). If 'Return Inputs' is enabled, the node forwards TRUE_IN when the condition evaluates to true, otherwise FALSE_IN. If disabled, it outputs True/False. Ideal for gating flows, choosing between alternatives, or building conditional logic based on values or computed states.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| condition| True| STRING (choice) | The condition to evaluate between A and B. Choices: A is TRUE, B is TRUE, A is NONE, B is NONE, A == B, A != B, A > B, A >= B, A < B, A <= B, A is B, A is not B, A in B, B in A, A & B, A \| B, A ^ B, CUSTOM. | A == B |
| require_inputs| True| BOOLEAN | If enabled (Return Inputs), forwards TRUE_IN/FALSE_IN based on result. If disabled, returns a boolean. | True |
| NOT| True| BOOLEAN | Inverts the result after evaluation. | False |
| custom_expression| True| STRING (multiline) | Expression to evaluate when condition is CUSTOM. You can refer to inputs as A/a and B/b. Supports most Python-like expressions and named globals from memory storage nodes. | 2*a == 5*b + 2 |
| A| False| ANY | First input value to test. Only required for conditions that reference A or when used in a custom expression that references A/a. | 5 |
| B| False| ANY | Second input value to test. Only required for conditions that reference B or when used in a custom expression that references B/b. | 5 |
| TRUE_IN| False| ANY | Value forwarded to the output if the condition evaluates to True (only used when 'Return Inputs' is enabled). | use this branch |
| FALSE_IN| False| ANY | Value forwarded to the output if the condition evaluates to False (only used when 'Return Inputs' is enabled). | fallback branch |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| *| ANY | If 'Return Inputs' is enabled: forwards TRUE_IN or FALSE_IN. If disabled: returns a boolean True/False. | True |

## Important Notes
- Condition defaults to evaluating A and/or B depending on the selected operation; only referenced inputs are lazily computed.
- When 'Return Inputs' is enabled, you must connect TRUE_IN and FALSE_IN to receive meaningful outputs; otherwise the output may be None.
- When using CUSTOM, both A and B must not be None if they are referenced in the expression.
- The NOT flag inverts the final result (boolean inversion; for non-boolean compatible types, an appropriate bitwise inversion is applied).
- For equality/inequality with tensors or complex types, specialized comparisons are used; ensure types are compatible with the chosen operator.
- Custom expressions can reference named global variables from memory/storage nodes in addition to A/a and B/b.

## Troubleshooting
- Condition evaluates unexpectedly: Verify the data types of A and B match the operator (e.g., avoid comparing incompatible types).
- No output or None when 'Return Inputs' is enabled: Ensure both TRUE_IN and FALSE_IN are connected; the node forwards one of them.
- CUSTOM expression error or always False: Check that the expression syntax is valid and that referenced variables (A/a, B/b) are provided and not None.
- Membership checks fail (A in B / B in A): Ensure the right-hand operand supports membership (e.g., list, dict, string).
- Bitwise operators (A & B, A | B, A ^ B) misbehave: Provide types that implement these operations (e.g., booleans, integers, or tensors with defined bitwise ops).
- Inverted results confusing: Temporarily disable NOT to confirm the base condition result, then re-enable to invert.
