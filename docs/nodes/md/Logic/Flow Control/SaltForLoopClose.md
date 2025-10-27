# For Loop Close (Deprecated)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Closes a simple for-loop created with For Loop Open (Deprecated). It decrements a loop counter each iteration and continues looping while the counter stays greater than zero. Any linked values passed into the optional inputs are carried through and returned after the final iteration.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Flow Control/SaltForLoopClose.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node together with SaltForLoopOpen to perform a fixed-count loop. Connect the flow_control output from SaltForLoopOpen to this node’s flow_control input. Place the processing nodes between the open and close nodes, and feed any per-iteration state through the optional initial_value inputs so it is preserved and returned after the loop completes.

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
<tr><td style="word-wrap: break-word;">flow_control</td><td>True</td><td style="word-wrap: break-word;">FLOW_CONTROL</td><td style="word-wrap: break-word;">Flow control link from SaltForLoopOpen. Establishes the loop context and provides the internal loop counter reference.</td><td style="word-wrap: break-word;">Link from SaltForLoopOpen.flow_control</td></tr>
<tr><td style="word-wrap: break-word;">initial_value1</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional per-iteration value to carry through the loop and return at the end (slot 1).</td><td style="word-wrap: break-word;">any data type (e.g., integer 0, string "state", list, tensor, etc.)</td></tr>
<tr><td style="word-wrap: break-word;">initial_value2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional per-iteration value to carry through the loop and return at the end (slot 2).</td><td style="word-wrap: break-word;">any data type</td></tr>
<tr><td style="word-wrap: break-word;">initial_value3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional per-iteration value to carry through the loop and return at the end (slot 3).</td><td style="word-wrap: break-word;">any data type</td></tr>
<tr><td style="word-wrap: break-word;">initial_value4</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional per-iteration value to carry through the loop and return at the end (slot 4).</td><td style="word-wrap: break-word;">any data type</td></tr>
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
<tr><td style="word-wrap: break-word;">value1</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final carried value from slot 1 after the loop completes.</td><td style="word-wrap: break-word;">final aggregated integer</td></tr>
<tr><td style="word-wrap: break-word;">value2</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final carried value from slot 2 after the loop completes.</td><td style="word-wrap: break-word;">final list or object</td></tr>
<tr><td style="word-wrap: break-word;">value3</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final carried value from slot 3 after the loop completes.</td><td style="word-wrap: break-word;">final tensor/data</td></tr>
<tr><td style="word-wrap: break-word;">value4</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final carried value from slot 4 after the loop completes.</td><td style="word-wrap: break-word;">final string/state</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for modern, flexible loop control.
- Must be paired with SaltForLoopOpen. The flow_control input must come directly from the corresponding For Loop Open (Deprecated) node.
- Loop behavior: decrements the loop counter each iteration and continues while the counter > 0; stops when it reaches 0.
- Optional initial_value inputs are pass-through state holders for data you want to persist and return after the loop finishes.
- Raw link requirement: flow_control and optional values are expected to be connected from other nodes (not set as literal values).
- Internally relies on other nodes (e.g., integer math and comparisons) to compute the loop condition; ensure the related node pack is available if you customize or inspect the expanded graph.

## Troubleshooting
- Loop does not execute: Ensure the remaining count provided to SaltForLoopOpen is greater than 0 and that flow_control is connected correctly.
- Loop never terminates: Verify the loop counter wiring is intact and not overridden; SaltForLoopOpen should provide the initial count.
- Missing or None outputs: Confirm that your processing nodes correctly feed back into the initial_value inputs so state is preserved across iterations.
- Node errors about missing operations: Install/update the Salt node pack to ensure supporting nodes (e.g., integer math/conditions) are available.
- Unexpected data type issues: Keep the same type flowing through a given initial_value slot across iterations to avoid downstream incompatibilities.
