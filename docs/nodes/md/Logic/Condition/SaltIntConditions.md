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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Left-hand integer operand for the comparison.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Right-hand integer operand for the comparison.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">ENUM ['==', '!=', '<', '>', '<=', '>=']</td><td style="word-wrap: break-word;">Relational operator to apply to a and b.</td><td style="word-wrap: break-word;">>=</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">The boolean outcome of the specified comparison between a and b.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The integer inputs accept a very large range and step of 1; ensure values fit your intended logic.
- Supported operations are limited to: ==, !=, <, >, <=, >=.
- If an invalid operation is provided, the result defaults to false and a warning may be logged.

## Troubleshooting
- Unexpected false result: Verify the chosen operation matches your intention (e.g., use >= instead of > when equality should pass).
- Type mismatch errors: Ensure both inputs are integers; convert from other types before connecting.
- Boundary comparisons fail: Check large integer values for correctness and off-by-one errors in your logic.
