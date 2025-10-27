# Loop Close

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Completes and advances a Loop created with Loop Open. Evaluates a close-condition each iteration, forwards updated data back into the loop, and signals when the loop has finished. If the loop is finished or the close-condition evaluates to False, it outputs final values and stops iterating.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltLoopClose.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use Loop Close together with Loop Open to build iterative sections in your workflow. Connect the LOOP output from Loop Open to the LOOP input here, and feed any evolving data (data, aux, aux2–aux4) back into Loop Open to preserve state between iterations. Set the condition input to control whether to continue or terminate on each close; when it becomes False or the loop is finished, the node outputs FINISHED? = True and the final data.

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
<tr><td style="word-wrap: break-word;">LOOP</td><td>True</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Loop token/dictionary from Loop Open that carries loop state (id, index, step, finished, etc.). Must be connected directly from Loop Open.</td><td style="word-wrap: break-word;">Connected from Loop Open → LOOP</td></tr>
<tr><td style="word-wrap: break-word;">condition</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Expression evaluated on each close to decide whether to continue iterating. If empty, it is treated as True.</td><td style="word-wrap: break-word;">index < end and condition_open</td></tr>
<tr><td style="word-wrap: break-word;">data</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Primary data being iterated and mutated across iterations. Connect this to the corresponding data output of Loop Open to carry state forward.</td><td style="word-wrap: break-word;">Image, list, dict, or any object</td></tr>
<tr><td style="word-wrap: break-word;">aux</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Auxiliary data slot to persist additional state across iterations.</td><td style="word-wrap: break-word;">Running statistics object</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Auxiliary data slot 2 for additional iterative state.</td><td style="word-wrap: break-word;">Accumulator list</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Auxiliary data slot 3 for additional iterative state.</td><td style="word-wrap: break-word;">Boolean flags map</td></tr>
<tr><td style="word-wrap: break-word;">aux4</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Auxiliary data slot 4 for additional iterative state.</td><td style="word-wrap: break-word;">Intermediate embeddings</td></tr>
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
<tr><td style="word-wrap: break-word;">FINISHED?</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">True when the loop has finished (either completed or close-condition evaluated to False).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">data</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final value of the primary data after the loop completes, or the current value passed through during iteration.</td><td style="word-wrap: break-word;">Final processed image</td></tr>
<tr><td style="word-wrap: break-word;">aux</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final value of aux state (if used).</td><td style="word-wrap: break-word;">Final statistics object</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final value of aux2 state (if used).</td><td style="word-wrap: break-word;">Final list</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final value of aux3 state (if used).</td><td style="word-wrap: break-word;">Final flags map</td></tr>
<tr><td style="word-wrap: break-word;">aux4</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Final value of aux4 state (if used).</td><td style="word-wrap: break-word;">Final embeddings</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Condition behavior: an empty condition string is treated as True. The loop stops if LOOP.finished is True or the close condition evaluates to False.
- LOOP must come directly from Loop Open. The LOOP input is a special token/dictionary carrying loop state; do not substitute other data.
- To preserve evolving data across iterations, route the data and aux outputs from Loop Open into this node’s matching inputs, and ensure Loop Open’s outputs are used downstream.
- This node dynamically clones and re-runs the subgraph between Loop Open and Loop Close each iteration; it requires an up-to-date ComfyUI that supports execution inversion.
- Index advancement is managed internally: Loop Close schedules the next iteration by updating Loop Open with the next index via index_override.

## Troubleshooting
- Loop never starts: Ensure Loop Open’s condition evaluates to True and that the LOOP output from Loop Open is connected to Loop Close’s LOOP input.
- Loop stops immediately: Check the close condition; if it evaluates to False at the first pass, the loop will end. Also confirm LOOP.finished is not already True.
- Data not updating across iterations: Make sure you connect the same data/aux lines between Loop Open and Loop Close so state is preserved.
- Graph doesn’t iterate or errors about execution inversion: Update ComfyUI to a version that supports execution inversion and dynamic graph expansion.
- Unexpected condition errors: Verify your condition expression references valid variables (e.g., index, step, end, condition_open) that exist in the provided LOOP/context.
