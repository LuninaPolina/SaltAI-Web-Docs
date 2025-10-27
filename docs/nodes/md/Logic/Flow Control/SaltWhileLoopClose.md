# While Loop Close (Deprecated)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Closes a While loop started by While Loop Open and manages loop iteration. If the condition is true, it re-expands the loop body for another iteration; if false, it stops and returns the current carried values. Supports up to 5 loop-carried values of any type.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Flow Control/SaltWhileLoopClose.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node together with While Loop Open (Deprecated) to build a while-style loop in a graph. Connect the FLOW_CONTROL output from the corresponding While Loop Open to this node’s flow_control input, provide a condition (typically from a comparison), and feed any loop-carried values into the optional initial_value sockets. The outputs provide the loop’s carried values either after all iterations (when the condition becomes false) or during iterative expansion.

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
<tr><td style="word-wrap: break-word;">flow_control</td><td>True</td><td style="word-wrap: break-word;">FLOW_CONTROL</td><td style="word-wrap: break-word;">Control link from the matching While Loop Open node. Establishes loop pairing and scope.</td><td style="word-wrap: break-word;">Link from SaltWhileLoopOpen: FLOW_CONTROL output</td></tr>
<tr><td style="word-wrap: break-word;">condition</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Loop continuation condition. When true, the loop iterates again; when false, the loop terminates.</td><td style="word-wrap: break-word;">Output of a comparison such as a > 0</td></tr>
<tr><td style="word-wrap: break-word;">initial_value0</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Loop-carried value slot 0. Any type is accepted.</td><td style="word-wrap: break-word;">Integer counter, e.g., 10</td></tr>
<tr><td style="word-wrap: break-word;">initial_value1</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Loop-carried value slot 1. Any type is accepted.</td><td style="word-wrap: break-word;">Accumulator or list</td></tr>
<tr><td style="word-wrap: break-word;">initial_value2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Loop-carried value slot 2. Any type is accepted.</td><td style="word-wrap: break-word;">Tensor or image</td></tr>
<tr><td style="word-wrap: break-word;">initial_value3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Loop-carried value slot 3. Any type is accepted.</td><td style="word-wrap: break-word;">Text or dict</td></tr>
<tr><td style="word-wrap: break-word;">initial_value4</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Loop-carried value slot 4. Any type is accepted.</td><td style="word-wrap: break-word;">Boolean flag</td></tr>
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
<tr><td style="word-wrap: break-word;">value0</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final or current carried value from slot 0 after loop termination or iteration expansion.</td><td style="word-wrap: break-word;">Updated counter value</td></tr>
<tr><td style="word-wrap: break-word;">value1</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final or current carried value from slot 1 after loop termination or iteration expansion.</td><td style="word-wrap: break-word;">Updated accumulator/list</td></tr>
<tr><td style="word-wrap: break-word;">value2</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final or current carried value from slot 2 after loop termination or iteration expansion.</td><td style="word-wrap: break-word;">Updated tensor/image</td></tr>
<tr><td style="word-wrap: break-word;">value3</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final or current carried value from slot 3 after loop termination or iteration expansion.</td><td style="word-wrap: break-word;">Updated text/dict</td></tr>
<tr><td style="word-wrap: break-word;">value4</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final or current carried value from slot 4 after loop termination or iteration expansion.</td><td style="word-wrap: break-word;">Updated boolean flag</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node is deprecated. Prefer using Loop Open and Loop Close for new graphs.
- Must be paired with the corresponding While Loop Open (Deprecated) via the flow_control link; mismatched or missing pairing will break the loop.
- The condition input is required and must be connected; the loop runs again while this evaluates to true.
- Supports exactly 5 loop-carried value sockets (initial_value0 through initial_value4). All are optional and accept any type.
- When the condition is false, the node returns the provided initial_value inputs as outputs (the current carried state).
- Hidden parameters (DYNPROMPT and UNIQUE_ID) are managed by the system; users typically do not set them manually.

## Troubleshooting
- Loop never terminates: Ensure the condition can become false and that your loop-carried values update each iteration.
- Outputs are None or unexpected: Provide initial_value inputs and verify the loop body updates and reconnects them correctly to the close node.
- No iteration occurs: Verify the condition is true at least once and that flow_control is linked from the matching While Loop Open.
- Graph/reference errors or expansion issues: Check that all nodes between While Loop Open and Close are properly connected and types are consistent.
- Using with For loops: The deprecated For Loop nodes may wrap this while mechanism internally; ensure comparison/condition is wired as expected.
