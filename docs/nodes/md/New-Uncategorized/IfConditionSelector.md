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

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">condition</td><td>True</td><td style="word-wrap: break-word;">STRING (choice)</td><td style="word-wrap: break-word;">The condition to evaluate between A and B. Choices: A is TRUE, B is TRUE, A is NONE, B is NONE, A == B, A != B, A > B, A >= B, A < B, A <= B, A is B, A is not B, A in B, B in A, A & B, A \| B, A ^ B, CUSTOM.</td><td style="word-wrap: break-word;">A == B</td></tr>
<tr><td style="word-wrap: break-word;">require_inputs</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If enabled (Return Inputs), forwards TRUE_IN/FALSE_IN based on result. If disabled, returns a boolean.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">NOT</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Inverts the result after evaluation.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">custom_expression</td><td>True</td><td style="word-wrap: break-word;">STRING (multiline)</td><td style="word-wrap: break-word;">Expression to evaluate when condition is CUSTOM. You can refer to inputs as A/a and B/b. Supports most Python-like expressions and named globals from memory storage nodes.</td><td style="word-wrap: break-word;">2*a == 5*b + 2</td></tr>
<tr><td style="word-wrap: break-word;">A</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">First input value to test. Only required for conditions that reference A or when used in a custom expression that references A/a.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">B</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Second input value to test. Only required for conditions that reference B or when used in a custom expression that references B/b.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">TRUE_IN</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Value forwarded to the output if the condition evaluates to True (only used when 'Return Inputs' is enabled).</td><td style="word-wrap: break-word;">use this branch</td></tr>
<tr><td style="word-wrap: break-word;">FALSE_IN</td><td>False</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">Value forwarded to the output if the condition evaluates to False (only used when 'Return Inputs' is enabled).</td><td style="word-wrap: break-word;">fallback branch</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">ANY</td><td style="word-wrap: break-word;">If 'Return Inputs' is enabled: forwards TRUE_IN or FALSE_IN. If disabled: returns a boolean True/False.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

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
