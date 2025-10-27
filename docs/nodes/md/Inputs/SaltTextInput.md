# Text

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Provides a simple, user-facing text field for entering freeform text at run time. It supports single-line and multi-line input and forwards the text downstream while also emitting a UI preview/update for the workflow panel.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/SaltTextInput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need to manually supply a string into a workflow—such as prompts, messages, configuration strings, or any textual parameter. Place it early in the workflow and connect its output to nodes that consume text (e.g., generators, processors, or messaging nodes).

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
<tr><td style="word-wrap: break-word;">input</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The text to pass into the workflow. Accepts empty or multi-line strings.</td><td style="word-wrap: break-word;">Write a friendly welcome message about our new product launch.</td></tr>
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
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">The exact text provided in the input field, forwarded for downstream use and accompanied by a UI update payload.</td><td style="word-wrap: break-word;">Write a friendly welcome message about our new product launch.</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node supports multi-line text; line breaks are preserved in the output.
- If the input is left blank, it emits an empty string.
- It emits UI update information for display panels but the primary value is the raw text on the output pin.
- The node is categorized under SALT/Inputs and can function as a terminal display source if not connected further.
- Dynamic prompt features are not applied; the text is passed through as-is.

## Troubleshooting
- If downstream nodes receive nothing, ensure the input field is not empty and the output is connected.
- If the preview panel shows no update, verify the workflow has run and that the node remains in the graph (UI updates are tied to the node's unique ID).
- If formatting appears lost in a downstream consumer, confirm that consumer supports multi-line strings; this node preserves newlines, but downstream nodes may not.
