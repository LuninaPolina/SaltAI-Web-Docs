# Debug Print

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Utility node that logs a readable summary of any incoming value (including its structure/type) to the console and passes the value through unchanged. It supports arbitrary types, including lists, tuples, dicts, strings, numbers, booleans, and tensors.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Logic Utility/SaltDebugPrint.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to inspect data flowing through your workflow without interrupting execution. Place it between nodes to verify intermediate values, shapes, or structures during troubleshooting or development.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Any value you want to inspect. The node will generate a concise, human-readable summary (e.g., Tensor shape, list/tuple/dict structure).</td><td style="word-wrap: break-word;">Tensor[1, 3, 512, 512] or {'prompt': 'hello', 'steps': 30}</td></tr>
<tr><td style="word-wrap: break-word;">label</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A label to prefix the debug message, helping you identify where the log came from. Although marked required, you can provide an empty string if you don't need a label.</td><td style="word-wrap: break-word;">encode_step_1</td></tr>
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
<tr><td style="word-wrap: break-word;">value</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The original value, passed through unchanged so it can continue in the workflow.</td><td style="word-wrap: break-word;">Same as the provided input value</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Logging is emitted at debug level. If your logger is not set to show debug logs, you might not see any output.
- Tensor values are summarized by shape (e.g., Tensor[1, 3, 512, 512]) rather than full contents.
- Large or deeply nested lists/tuples/dicts are fully traversed to build the summary string, which may add overhead for very large structures.
- Unknown or custom object types are represented by their class name.
- If an error occurs while summarizing the value, the node falls back to stringifying the value and still passes it through unchanged.

## Troubleshooting
- No output visible: Ensure logging level includes debug and that console/log capture is configured correctly.
- Output only shows tensor shape: This is by design. If you need full tensor content, inspect it upstream/downstream with a specialized node.
- Performance slowdown with huge structures: Consider placing the node only where needed or sampling/summarizing your data beforehand.
- Label is required but I don't want one: Provide an empty string "" to suppress a label prefix.
- Unexpected summary formatting: The node recursively summarizes lists/tuples/dicts. Verify your data is serializable or expect class-name fallbacks for custom types.
