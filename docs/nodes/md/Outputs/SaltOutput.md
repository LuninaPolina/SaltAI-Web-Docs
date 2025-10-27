# Output

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Finalizes and exports data from a Salt workflow. Depending on the selected output type, it saves images, zips files/text/json, or returns a string to the UI. It also generates UI metadata for the frontend to display and reference saved artifacts.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Outputs/SaltOutput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Place this node at the end of a workflow to persist results and make them available in the Salt UI. Choose the output_type based on what you want to export (e.g., saving image batches as PNG/JPEG, packaging content into a ZIP, archiving a filesystem path, or returning a plain string). Feed the produced tensor(s), string, list, dict, bytes, or path into output_data accordingly.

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
<tr><td style="word-wrap: break-word;">output_type</td><td>True</td><td style="word-wrap: break-word;">one of ['STRING', 'PNG', 'JPEG', 'WEBP', 'ZIP', 'Path']</td><td style="word-wrap: break-word;">How to export the data. STRING returns a text result for UI; PNG/JPEG save image tensors as numbered files; ZIP packages tensors, text, lists, or JSON into a zip; Path zips a file or directory from allowed locations.</td><td style="word-wrap: break-word;">PNG</td></tr>
<tr><td style="word-wrap: break-word;">output_data</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The data to export. Supported forms depend on output_type: for PNG/JPEG, a batched IMAGE tensor; for STRING, any value convertible to string; for ZIP, a batched IMAGE tensor, a string, a list of items (saved as text files), or a dict (saved as JSON); for Path, an absolute path within allowed directories.</td><td style="word-wrap: break-word;">IMAGE tensor batch or '/absolute/path/to/folder' or 'Some text' or {'key':'value'}</td></tr>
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
<tr><td style="word-wrap: break-word;">ui</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">No graph outputs; returns a UI payload containing salt_metadata and salt_output entries so the frontend can display/download results. For image types, includes an images array for previews.</td><td style="word-wrap: break-word;">{ 'ui': { 'salt_metadata': [...], 'salt_output': [...], 'images': [...] } }</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Supported data by type**: PNG/JPEG require an IMAGE tensor (batch) and save each image as a file; STRING returns a string to the UI only; ZIP supports IMAGE tensor (saved as PNGs), string (saved as .txt), list (each item saved as .txt), or dict (saved as .json); Path zips a file or directory.
- **Output location**: Files are saved under the Salt output directory into a unique subfolder named by a UUID. Filenames for images follow output_{unique_id}_0000.ext, output_{unique_id}_0001.ext, etc.
- **Allowed paths for 'Path'**: Only paths within the Salt input, output, or temp directories are accepted. Outside paths will raise an error.
- **No graph return values**: This is an output node; it terminates the data path and emits a UI payload rather than producing pipeline outputs.
- **WEBP selection**: Although WEBP appears in output_type options and is recognized for image previews, direct saving logic for WEBP is not implemented like PNG/JPEG. Prefer PNG/JPEG or ZIP for saving.
- **Batch handling**: When given a batched image tensor, all images are exported with sequential numbering.
- **Hidden parameters**: unique_id and output_subdir are provided by the system and influence naming/subfolder creation.
- **Metadata**: The node emits metadata (salt_metadata) with a unique reference UUID and flags indicating if the export is an asset (e.g., ZIP, Path, image types).

## Troubleshooting
- **PNG/JPEG save fails or nothing appears**: Ensure output_data is an IMAGE tensor (batched). Non-tensor input will be ignored for these types.
- **Path export error: 'not within allowed directories'**: Provide a path inside the Salt input, output, or temp directories only.
- **Path export error: 'does not exist'**: Verify the provided file or directory path exists and is accessible.
- **ZIP export produces empty or missing content**: Confirm output_data matches one of the supported forms (IMAGE tensor, string, list, or dict). Mismatched types will result in no files being added.
- **Unexpected behavior with WEBP**: Use PNG or JPEG for direct image saving, or select ZIP to package images as PNG files.
- **Permission or write errors**: Check that the Salt output directory is writable and has sufficient space.
- **Images not previewing in UI**: Previews are only auto-attached for PNG/JPEG (and WEBP in metadata). Confirm results include saved files and that the output_type is an image type.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Outputs/SaltOutput/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

