# While Loop Open (Deprecated)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Opens a legacy while-style loop segment. It emits a FLOW_CONTROL token and up to 5 initial values that are carried through the loop. Actual loop control (continue/stop) is handled by the paired While Loop Close node.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Flow Control/SaltWhileLoopOpen.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the beginning of a legacy while loop. Connect its FLOW_CONTROL output to the 'flow_control' input of SaltWhileLoopClose and wire the value outputs (value0..value4) into your loop body. Provide initial_value sockets to seed state for the first iteration. Prefer the newer Loop Open/Loop Close nodes for modern workflows.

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
<tr><td style="word-wrap: break-word;">condition</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Initial boolean condition placeholder. The open node does not enforce it; loop continuation is governed by While Loop Close.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">initial_value0</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Initial state/value for slot 0 to be passed into the loop.</td><td style="word-wrap: break-word;">0</td></tr>
<tr><td style="word-wrap: break-word;">initial_value1</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Initial state/value for slot 1 to be passed into the loop.</td><td style="word-wrap: break-word;">start</td></tr>
<tr><td style="word-wrap: break-word;">initial_value2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Initial state/value for slot 2 to be passed into the loop.</td><td style="word-wrap: break-word;">{'count': 1}</td></tr>
<tr><td style="word-wrap: break-word;">initial_value3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Initial state/value for slot 3 to be passed into the loop.</td><td style="word-wrap: break-word;">3.14</td></tr>
<tr><td style="word-wrap: break-word;">initial_value4</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Initial state/value for slot 4 to be passed into the loop.</td><td style="word-wrap: break-word;">[1, 2, 3]</td></tr>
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
<tr><td style="word-wrap: break-word;">FLOW_CONTROL</td><td style="word-wrap: break-word;">FLOW_CONTROL</td><td style="word-wrap: break-word;">Token used to pair with SaltWhileLoopClose to control loop expansion and execution.</td><td style="word-wrap: break-word;">Connect directly to SaltWhileLoopClose.flow_control</td></tr>
<tr><td style="word-wrap: break-word;">value0</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Pass-through of initial_value0 for use in the first iteration.</td><td style="word-wrap: break-word;">0</td></tr>
<tr><td style="word-wrap: break-word;">value1</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Pass-through of initial_value1 for use in the first iteration.</td><td style="word-wrap: break-word;">start</td></tr>
<tr><td style="word-wrap: break-word;">value2</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Pass-through of initial_value2 for use in the first iteration.</td><td style="word-wrap: break-word;">{'count': 1}</td></tr>
<tr><td style="word-wrap: break-word;">value3</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Pass-through of initial_value3 for use in the first iteration.</td><td style="word-wrap: break-word;">3.14</td></tr>
<tr><td style="word-wrap: break-word;">value4</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Pass-through of initial_value4 for use in the first iteration.</td><td style="word-wrap: break-word;">[1, 2, 3]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node is deprecated. Prefer using 'Loop Open' and 'Loop Close' for new workflows.
- Must be paired with SaltWhileLoopClose; the open node alone does not loop.
- The 'condition' input here is not enforced by this node; the close node evaluates the loop condition each iteration.
- Provides up to 5 wildcard state slots (initial_value0..4) to seed and carry data through the loop.
- FLOW_CONTROL output must connect to SaltWhileLoopClose.flow_control to function.

## Troubleshooting
- Loop never runs: Ensure SaltWhileLoopClose is connected and its 'condition' input evaluates to True on the first iteration.
- State not updating between iterations: Make sure outputs from your loop body are wired back into the corresponding 'initial_value' inputs on SaltWhileLoopClose.
- Unexpected stop after first iteration: Verify the boolean condition provided to SaltWhileLoopClose remains True until you intend to stop.
- Type/link errors: The value sockets are wildcard, but ensure consistent connections and that FLOW_CONTROL is only connected to the matching input on While Loop Close.
