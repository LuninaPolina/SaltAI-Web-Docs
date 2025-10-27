# Inspect

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Inspects any value flowing through your workflow, logs a readable summary, and shows it on the node UI. It also attempts to generate an image preview from tensors or base64-encoded image data. Designed to help debug and understand intermediate data without altering it.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Utilities/SaltInspect.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Place this node in-line wherever you want to observe data. Connect any output to its 'value' input. The node will display a formatted summary in its built-in UI and (when possible) render a preview image. Enable or disable logging to the system logs via the 'write_logs' toggle.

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
<tr><td style="word-wrap: break-word;">value</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The value to inspect. Accepts any data type (strings, numbers, dicts/lists, tensors, or objects). Strings containing JSON are formatted; base64 image strings are detected for preview; torch tensors are summarized and used directly for preview.</td><td style="word-wrap: break-word;">{"status":"ok","score":0.98}</td></tr>
<tr><td style="word-wrap: break-word;">write_logs</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, writes a formatted summary of the inspected value to the logs with separators. If false, only displays in the node UI.</td><td style="word-wrap: break-word;">true</td></tr>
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
<tr><td style="word-wrap: break-word;">value</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A formatted string representation of the input value. JSON strings are normalized; other values are converted to a readable string.</td><td style="word-wrap: break-word;">{"status":"ok","score":0.98}</td></tr>
<tr><td style="word-wrap: break-word;">image_preview</td><td style="word-wrap: break-word;">IMAGE</td><td style="word-wrap: break-word;">An image tensor preview if derivable from the input (e.g., torch tensor image, base64-encoded image string, or objects containing a tensor at .image). Falls back to a blank 64x64 image if no preview can be generated.</td><td style="word-wrap: break-word;">Tensor image representing a 64x64 RGB preview</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The node accepts any type via WILDCARD, but only certain types produce a preview: torch tensors with image-like shapes, base64-encoded images (data:image..., JPEG starting with /9j/, PNG starting with iVBOR), or objects exposing a tensor at .image.
- If no valid image is detected, a blank 64x64 RGB image is returned as a placeholder.
- JSON strings are detected and re-serialized for consistency; non-JSON strings are returned as-is.
- The node displays a readable summary in its UI; enabling 'write_logs' also writes the summary to logs with separators for easier scanning.
- Large tensors will be passed through for preview; consider performance implications when inspecting very large images or batches.
- Display name in UI is "Inspect" while the technical node type is "SaltInspect".

## Troubleshooting
- No text appears in the node UI: Ensure the node executed (upstream inputs are valid) and that the workflow UI extensions are loaded. Re-execute the graph or refresh the UI if needed.
- Image preview is blank: Confirm the input is an image-like torch tensor (e.g., [B,H,W,C] or [H,W,C]) or a valid base64 image string (data:image..., /9j/, or iVBOR prefixes). Otherwise, a blank placeholder is expected.
- Output shows "Base64 Image" but no preview: The base64 content may be malformed or incomplete. Verify the string is a complete image payload or embedded in JSON with the full data string.
- Logs are empty despite enabling 'write_logs': Check application logging configuration and permissions; verify the node executed by reviewing upstream nodes and execution status.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Utilities/SaltInspect/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

