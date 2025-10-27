# Lazy Conditional

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates up to 10 condition/value pairs in order and returns the first value whose corresponding condition is true. Uses lazy evaluation so only the value for the selected branch (and any required conditions) is computed/requested, which helps avoid unnecessary processing.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltLazyConditional.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to build if/elif/else-style logic in your graph. Connect conditionN inputs (booleans) and their matching valueN branches. The node checks condition1 through condition10 in order and outputs the first matching value. If no conditions are true, it returns the else value. This is ideal when branch computations are expensive and should only be executed if needed.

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
<tr><td style="word-wrap: break-word;">condition1</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">First condition to test. If true, value1 is selected.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">value1</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition1 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch A output</td></tr>
<tr><td style="word-wrap: break-word;">condition2</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Second condition to test (checked only if condition1 is false).</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition2 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch B output</td></tr>
<tr><td style="word-wrap: break-word;">condition3</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Third condition to test (checked after condition2).</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition3 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">123</td></tr>
<tr><td style="word-wrap: break-word;">condition4</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Fourth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value4</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition4 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">{'key': 'value'}</td></tr>
<tr><td style="word-wrap: break-word;">condition5</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Fifth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value5</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition5 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch E output</td></tr>
<tr><td style="word-wrap: break-word;">condition6</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Sixth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value6</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition6 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch F output</td></tr>
<tr><td style="word-wrap: break-word;">condition7</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Seventh condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value7</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition7 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch G output</td></tr>
<tr><td style="word-wrap: break-word;">condition8</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Eighth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value8</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition8 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch H output</td></tr>
<tr><td style="word-wrap: break-word;">condition9</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Ninth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value9</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition9 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch I output</td></tr>
<tr><td style="word-wrap: break-word;">condition10</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Tenth condition to test.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">value10</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output if condition10 is true. Lazily evaluated.</td><td style="word-wrap: break-word;">Branch J output</td></tr>
<tr><td style="word-wrap: break-word;">else</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Fallback value if none of the conditions are true. Lazily evaluated.</td><td style="word-wrap: break-word;">Default output</td></tr>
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
<tr><td style="word-wrap: break-word;">value</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The selected output from the first true condition's matching value, or the else value if no conditions are true.</td><td style="word-wrap: break-word;">Branch A output</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Order matters: the node returns the value for the first condition that evaluates to true.
- All inputs are optional by design, but missing required ones will be requested at runtime due to lazy evaluation.
- Only the selected branch's value is evaluated; other branches are not computed, which can save processing time.
- If no conditions are true and the else input is not provided, the output will be None.
- WILDCARD means any type can be passed, but ensure downstream nodes accept the type that will be produced.
- Conditions 2–10 are marked as lazy and forceInput; they should be connected if you intend to use them.

## Troubleshooting
- Output is None: No conditions were true and 'else' was not connected; provide an else value.
- Node keeps requesting inputs: A required condition/value for the current evaluation path is missing; connect the requested input.
- Unexpected branch selected: Verify the boolean values and the order of conditions; the first true condition wins.
- Downstream type errors: Ensure all possible branch outputs are of a type compatible with downstream nodes.
- Performance not improving: Confirm heavy computations are placed behind branch values so they are only evaluated when their condition is true.
