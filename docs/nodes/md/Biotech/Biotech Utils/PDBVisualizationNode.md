# PDB Visualization

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Renders an interactive 3D viewer for a protein structure from a PDB-formatted string. The node uploads the structure to a remote service and returns a full HTML page embedding the Mol* (Molstar) viewer configured for a clean, full-screen experience.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/PDBVisualizationNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a protein structure as a PDB string (for example, from prediction or parsing steps) and need a ready-to-display HTML viewer. Typically placed after nodes that generate or fetch PDB content; the resulting HTML can be shown in a web/HTML-capable viewer within your workflow or application.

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
<tr><td style="word-wrap: break-word;">pdb_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Raw PDB content as a text string (ATOM/HETATM records etc.). This should be a valid PDB file content in string form.</td><td style="word-wrap: break-word;">HEADER TEST STRUCTURE\nATOM      1  N   MET A   1      11.104  13.207   8.678  1.00 20.00           N\n...</td></tr>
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
<tr><td style="word-wrap: break-word;">html</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A complete HTML document that embeds the Mol* (Molstar) protein viewer pointed at the uploaded structure. Can be rendered directly in an HTML-capable panel or saved as an .html file.</td><td style="word-wrap: break-word;"><!DOCTYPE html><html><head><title>Full Screen Protein Viewer</title>...</head><body>...<iframe src="https://molstar.org/viewer/?structure-url=..." allowfullscreen></iframe>...</body></html></td></tr>
</tbody>
</table>
</div>

## Important Notes
- The node requires network access to upload the PDB and to load the Mol* viewer.
- Input must be a valid PDB-formatted string; invalid content will cause the upload or viewer to fail.
- The output is a full HTML page intended for direct rendering; if you need an embeddable snippet, extract the iframe block or adapt as needed.
- Long uploads or large PDBs may take time; the operation uses a generous timeout and will error if the remote service is unreachable or returns a non-200 status.
- Viewer controls are minimized by default for a clean, full-screen view.

## Troubleshooting
- Upload error or non-200 response: Verify the remote service is reachable and configured, and that the PDB string is valid.
- Blank or failed viewer: Ensure your environment can reach external URLs (molstar.org) and that firewalls or CSP are not blocking the iframe.
- Malformed display or partial load: Check that the returned HTML is rendered in a full HTML-capable container, not a plain text view.
- Large PDBs or timeouts: Reduce structure size, increase any external timeout settings if configurable, or retry during lower network load.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/PDBVisualizationNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

