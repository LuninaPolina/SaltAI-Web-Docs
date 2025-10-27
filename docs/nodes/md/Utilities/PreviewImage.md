# Preview Image

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Displays incoming images in the UI as a live preview during workflow execution. Acts as a terminal/output node that does not forward data or write files. Useful for visually inspecting the results of upstream image-processing nodes, including batched images.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Utilities/PreviewImage.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of an image-processing branch when you want to see the generated image(s) in the Salt/ComfyUI interface without saving them to disk. Connect the IMAGE output of any upstream node (e.g., generation or processing node) into Preview Image to visualize the result during execution. For persistent outputs, pair or replace with Save Image.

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
<tr><td style="word-wrap: break-word;">images</td><td>True</td><td style="word-wrap: break-word;">IMAGE</td><td style="word-wrap: break-word;">The image or batch of images to preview. Connect the IMAGE output from upstream nodes.</td><td style="word-wrap: break-word;">IMAGE output from a sampler or image processing node</td></tr>
<tr><td style="word-wrap: break-word;">prompt</td><td>False</td><td style="word-wrap: break-word;">PROMPT</td><td style="word-wrap: break-word;">Hidden metadata about the workflow prompt context. Automatically provided by the system; no user input required.</td><td style="word-wrap: break-word;">Not specified</td></tr>
<tr><td style="word-wrap: break-word;">extra_pnginfo</td><td>False</td><td style="word-wrap: break-word;">EXTRA_PNGINFO</td><td style="word-wrap: break-word;">Hidden metadata for embedding additional information in PNGs. Automatically provided; not user-controlled here.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Outputs

No outputs

## Important Notes
- Preview Image is an output/sink node: it has no outputs and does not save files.
- It is intended for on-screen visualization only. Use Save Image to write files to disk.
- Handles batches: multiple images may be shown if a batch is provided.
- Hidden inputs (prompt and extra_pnginfo) are auto-managed by the runtime—no configuration needed.
- Preview visibility depends on running with a UI; headless runs may not display previews.

## Troubleshooting
- No preview appears: make sure the node is connected to a valid IMAGE output and the workflow actually executed.
- Nothing displays for batches: verify the upstream node produced images (non-empty batch) and that execution completed.
- Previews look low/slow: large images or big batches may impact UI responsiveness; reduce batch size or resolution.
- Need files but only seeing previews: replace or add a Save Image node to persist outputs.
- Running remotely/headless: previews may not render in the UI; use Save Image or check execution logs.
