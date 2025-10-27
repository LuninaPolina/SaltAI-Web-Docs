# Int Math Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs basic arithmetic on two integers. Supports addition, subtraction, multiplication, integer division, modulo, and exponentiation. Division and modulo by zero are safely handled by returning 0 and issuing a warning.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Logic Utility/SaltIntMathOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need integer arithmetic in a workflow, such as updating counters, computing indices, generating loop step values, or preparing inputs for comparison/condition nodes. Select the operation and provide two integer operands; the node returns a single integer result.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">First integer operand used in the selected operation.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Second integer operand used in the selected operation.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['add', 'subtract', 'multiply', 'divide', 'modulo', 'power']</td><td style="word-wrap: break-word;">The mathematical operation to perform on a and b.</td><td style="word-wrap: break-word;">divide</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">The integer result of the chosen operation.</td><td style="word-wrap: break-word;">3</td></tr>
</tbody>
</table>
</div>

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
