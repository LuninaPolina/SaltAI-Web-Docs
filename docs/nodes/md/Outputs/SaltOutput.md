# Output

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Finalizes and exposes workflow results. Depending on the selected output type, it either saves files (images or ZIPs) to the output directory and returns metadata for the UI, or forwards plain text as a UI result. This node is typically the terminal step and does not produce downstream graph outputs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Outputs/SaltOutput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of a workflow to persist results or present them to the UI. Select PNG/JPEG to save image batches from a tensor, ZIP to package tensors (as images), text, lists of strings, or JSON into an archive, or Path to zip an existing file/folder from allowed directories. STRING is used to present text output directly in the UI without saving files.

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
<tr><td style="word-wrap: break-word;">output_type</td><td>True</td><td style="word-wrap: break-word;">STRING (enum)</td><td style="word-wrap: break-word;">Selects how to emit the result. Supported values: STRING, PNG, JPEG, WEBP, ZIP, Path. PNG/JPEG save image batches; ZIP creates an archive from supported data; Path zips an allowed filesystem path; STRING forwards text to UI. Note: WEBP is listed but not saved as files by this node.</td><td style="word-wrap: break-word;">PNG</td></tr>
<tr><td style="word-wrap: break-word;">output_data</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The data to output. Expected types depend on output_type: PNG/JPEG require an image tensor (batch). ZIP accepts a tensor (saved as PNG images), a string (saved as a .txt), a list of strings (multiple .txt files), or a dict (saved as .json). Path requires a string path within allowed directories. STRING accepts any value and forwards it as text.</td><td style="word-wrap: break-word;">Image tensor batch for PNG/JPEG; {'key': 'value'} for ZIP; '/absolute/path/to/folder' for Path; 'Result text' for STRING.</td></tr>
</tbody>
</table>
</div>

## Outputs

No outputs

## Important Notes
- PNG/JPEG require output_data to be an image tensor batch; each batch element is saved as a separate file.
- ZIP behavior varies by input: tensor -> images (PNG) zipped; string -> single .txt zipped; list of strings -> multiple .txt files zipped; dict -> .json zipped.
- Path requires an existing file or directory located within allowed directories (input, output, or temp). Disallowed or non-existent paths will cause an error.
- STRING outputs are not saved to disk; they are forwarded as text in the UI result list.
- WEBP is present as an option but is not saved as image files by this node; selecting WEBP will not produce saved image files.
- This node is terminal (no downstream outputs). It returns a UI metadata object for display and references to any saved files.

## Troubleshooting
- Selecting PNG/JPEG but providing non-tensor data: Convert or supply a valid image tensor batch to save images.
- ZIP with unsupported data type: Ensure output_data is a tensor, string, list of strings, or dict for ZIP.
- Path errors (disallowed or missing): Provide an existing path within the allowed directories (input/output/temp).
- No files appear when choosing WEBP: The node does not implement saving WEBP files; use PNG or JPEG instead.
- ZIP created but empty: Verify that the provided data produced files (e.g., tensor had images, list/dict not empty) and that no errors were logged.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Outputs/SaltOutput/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

