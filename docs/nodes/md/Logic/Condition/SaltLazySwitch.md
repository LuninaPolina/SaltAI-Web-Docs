# Lazy Switch

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Selects between two inputs based on a boolean switch, with lazy evaluation so only the needed input is computed/requested. It accepts any data type (wildcard) and forwards the chosen value unchanged. Useful for gating expensive branches without evaluating the unselected path.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltLazySwitch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to route data conditionally without incurring the cost of computing both branches. Connect a boolean to 'switch', then provide the values for 'on_false' and 'on_true'. Only the input corresponding to the switch value will be requested/evaluated and passed through to downstream nodes.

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
<tr><td style="word-wrap: break-word;">switch</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Controls which input is forwarded. If true, 'on_true' is selected; if false, 'on_false' is selected.</td><td style="word-wrap: break-word;">true</td></tr>
<tr><td style="word-wrap: break-word;">on_false</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output when switch is false. Marked lazy: it will only be requested/evaluated if the switch is false.</td><td style="word-wrap: break-word;">An IMAGE, TEXT, or any other supported type</td></tr>
<tr><td style="word-wrap: break-word;">on_true</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Value to output when switch is true. Marked lazy: it will only be requested/evaluated if the switch is true.</td><td style="word-wrap: break-word;">An IMAGE, TEXT, or any other supported type</td></tr>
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
<tr><td style="word-wrap: break-word;">value</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The selected input value based on the switch.</td><td style="word-wrap: break-word;">If switch is true: the connected on_true value; otherwise the on_false value</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Lazy behavior**: Only the branch required by the switch is evaluated/requested. The other branch is not computed.
- **Type flexibility**: Inputs and output are wildcard; ensure the selected value type matches downstream expectations.
- **Required connections**: Although both inputs are required by schema, each is only demanded when its branch is selected. If the needed branch is unconnected when required, execution will request it or fail.
- **Category**: SALT/Logic

## Troubleshooting
- **Selected branch not connected**: If execution halts requesting an input, connect the required branch (on_true when switch is true, on_false when false).
- **Downstream type mismatch**: If downstream nodes error, ensure both possible outputs (from on_true/on_false) are compatible with what downstream expects.
- **Unexpected None output**: This can occur if the needed branch is missing or produced no value. Verify the selected input is properly connected and producing data.
- **Switch value not changing output**: Confirm the boolean 'switch' input is correctly wired and delivering the intended true/false value.
