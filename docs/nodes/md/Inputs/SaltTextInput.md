# Text

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Provides a user-editable text field for workflows. Supports single-line and multi-line input and passes the entered text downstream for further processing. Also surfaces the entered text in the UI so it can be viewed during runs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/SaltTextInput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to enter prompts, parameters, or any free-form text that other nodes in the workflow will consume. Common in prompt-driven pipelines, configuration text entry, or as a simple text source for testing downstream logic.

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
<tr><td style="word-wrap: break-word;">input</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The text to pass through the workflow. Accepts single-line or multi-line content.</td><td style="word-wrap: break-word;">Write a 2-sentence summary of the following topic: renewable energy.</td></tr>
<tr><td style="word-wrap: break-word;">unique_id</td><td>False</td><td style="word-wrap: break-word;">UNIQUE_ID</td><td style="word-wrap: break-word;">Hidden system field used to track the node instance for UI updates. Not user-editable.</td><td style="word-wrap: break-word;">123456789</td></tr>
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
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The text provided by the user. Can be connected to nodes that accept text or general-purpose inputs.</td><td style="word-wrap: break-word;">The quick brown fox jumps over the lazy dog.</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Supports multi-line entry; newlines are preserved.
- If no text is provided, an empty string is emitted.
- Output type is wildcard for flexible connections, but downstream nodes must still be able to handle string content.
- The node also updates the UI with the entered text so it can be viewed in run/output panels.

## Troubleshooting
- Entered nothing and downstream node failed: Provide a non-empty string or add validation upstream.
- Downstream node rejects the connection: Ensure the receiving node accepts string input, even though this node advertises a wildcard output.
- Line breaks not appearing as expected in the consumer: Verify the downstream node preserves or interprets newline characters correctly.
