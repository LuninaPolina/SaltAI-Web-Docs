# Bool Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs basic boolean logic on two boolean inputs. Supports AND, OR, XOR, and a unary NOT on the first input. If an unknown operation is selected or an error occurs, the node returns False.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltBoolOperationNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to combine or invert boolean conditions in logic flows. Typical usage includes aggregating results from condition or conversion nodes (e.g., after converting values to booleans) to control execution paths based on complex logical rules.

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
<tr><td style="word-wrap: break-word;">a</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">First boolean input used in all operations. When using NOT a, only this input is evaluated.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">b</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Second boolean input used for AND, OR, and XOR operations. Ignored when the operation is NOT a.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">op</td><td>True</td><td style="word-wrap: break-word;">select</td><td style="word-wrap: break-word;">The boolean operation to apply. Options: a AND b, a OR b, a XOR b, NOT a.</td><td style="word-wrap: break-word;">a XOR b</td></tr>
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
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">The evaluated boolean result of the selected operation.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For the NOT a operation, input b is ignored but still required by the interface.
- XOR performs a logical exclusive OR on the two boolean inputs.
- If inputs are not booleans, convert them first (e.g., with a boolean conversion node) to avoid unexpected results.
- On unknown operations or internal errors, the node returns False.

## Troubleshooting
- If result is always False, verify that the selected operation is valid and inputs are proper booleans.
- If b seems to have no effect, ensure the operation is not set to NOT a (which ignores b).
- If inputs originate from non-boolean nodes, add a conversion step to BOOLEAN to prevent implicit casting issues.
