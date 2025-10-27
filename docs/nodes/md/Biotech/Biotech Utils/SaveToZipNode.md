# Save To Zip

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Collects any number of connected node outputs, organizes them into a structured temporary folder, and creates a ZIP archive. It can leverage metadata from upstream nodes to preserve folder/file names and optionally include seeds and configs. Returns a path linking to the output folder that contains the generated ZIP.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/SaveToZipNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of a workflow to bundle intermediate and final results into a single downloadable zip. Connect any outputs (text, structured data, or metadata-enhanced biotech formats) to results_1, then results_2, etc. Finally, connect the node’s url output to an Output node to click and download the archive from the UI.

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
<tr><td style="word-wrap: break-word;">results_1</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">First result to include in the archive. Accepts any output from any node. If upstream values carry Salt metadata, they will be saved with appropriate folder/file names and optional seeds/configs.</td><td style="word-wrap: break-word;">Any node output (e.g., a PDB dict, text result, JSON-like data)</td></tr>
<tr><td style="word-wrap: break-word;">results_2..results_101</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Additional results to include. Each becomes available after connecting the previous one (results_i unlocks results_{i+1}).</td><td style="word-wrap: break-word;">Additional outputs from various nodes</td></tr>
<tr><td style="word-wrap: break-word;">workflow_execution_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">System-provided execution identifier used to create a unique zip location. Not user-editable.</td><td style="word-wrap: break-word;">SALTAI_WORKFLOW_EXECUTION_ID</td></tr>
<tr><td style="word-wrap: break-word;">id</td><td>False</td><td style="word-wrap: break-word;">UNIQUE_ID</td><td style="word-wrap: break-word;">System-provided node ID for internal wiring. Hidden.</td><td style="word-wrap: break-word;">auto-generated</td></tr>
<tr><td style="word-wrap: break-word;">prompt</td><td>False</td><td style="word-wrap: break-word;">PROMPT</td><td style="word-wrap: break-word;">System-provided workflow prompt structure. Hidden.</td><td style="word-wrap: break-word;">auto-provided workflow graph</td></tr>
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
<tr><td style="word-wrap: break-word;">url</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Path to the output folder that contains the created ZIP archive. Connect to an Output node to click and download locally.</td><td style="word-wrap: break-word;">/ComfyUI/output/<workflow_execution_id>_<index>/</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Metadata-aware saving: If an input carries Salt metadata (folder_name, file_name, seed, config), the node saves it accordingly and aggregates seeds/configs to seeds.json and configs.json at the archive root.
- Biotech dictionaries: For PDB/A3M dictionaries, each entry is saved as a separate file under a named subfolder.
- Non-metadata inputs: Saved under a folder named after the source node class, as text files named output_<output_id>.txt.
- Zip location: The ZIP is created under /ComfyUI/output/<workflow_execution_id>_<save_node_index>/<same>.zip. The node returns the parent folder path.
- Input chaining: Up to 101 inputs (results_1 to results_101). Each next input becomes visible once the previous is connected.
- Name collisions: If folder/file names would collide, numeric suffixes are appended to make them unique.
- Serialization: JSON-capable data is saved as pretty-printed JSON; otherwise data is stringified.
- Temporary data: The temporary assembly folder is removed after the ZIP is created.

## Troubleshooting
- No download link appears: Ensure the node’s url output is connected to an Output node and at least results_1 is provided.
- ZIP missing expected files: Verify upstream nodes provided Salt metadata or that your data is serializable; non-serializable data is saved as plain text.
- Folder/file name clashes: If multiple inputs map to the same folder/file, the node appends suffixes (_2, _3, ...)—check the archive for suffixed names.
- Permission or path errors: Confirm the environment has write access to /ComfyUI/output.
- Seeds/configs not included: These files are only created when inputs include corresponding Salt metadata.
- Biotech dict inputs saved unexpectedly: For dict-like PDB/A3M, entries are split into separate files; if this is undesired, adjust upstream data format.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/SaveToZipNode/Directory structure.png" alt="Directory structure" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Directory structure</figcaption>
</figure>

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/SaveToZipNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

