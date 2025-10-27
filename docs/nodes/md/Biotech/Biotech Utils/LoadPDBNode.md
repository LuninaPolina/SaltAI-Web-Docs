# Load PDB

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Ingests a PDB structure as a raw text string and tags it with a user-defined ID. Outputs a dictionary mapping the provided pdb_id to the PDB string, making it compatible with downstream nodes that expect the custom PDB type. Designed for easy entry of PDB content into workflows.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/LoadPDBNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of a structural biology workflow to introduce a PDB structure. Paste or programmatically supply a full PDB text block and assign a unique pdb_id. The output connects to nodes like PDB Visualization, PDB/CIF conversion, chain extraction, FASTA extraction, or batch/combiner nodes.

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
<tr><td style="word-wrap: break-word;">pdb_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The full PDB file content as a text string.</td><td style="word-wrap: break-word;">HEADER TEST PDB\nATOM      1  N   MET A   1      11.104  13.207   9.247  1.00 20.00           N\n...\nEND</td></tr>
<tr><td style="word-wrap: break-word;">pdb_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Identifier to assign to this PDB entry. Should be unique within the workflow and, if pairing with a corresponding FASTA, the FASTA sequence ID should match this value.</td><td style="word-wrap: break-word;">my_structure_A</td></tr>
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
<tr><td style="word-wrap: break-word;">structure.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A dictionary-like PDB object mapping pdb_id to the provided PDB string. Compatible with downstream PDB-processing nodes.</td><td style="word-wrap: break-word;">{'my_structure_A': 'HEADER TEST PDB\\nATOM ...\\nEND'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- IDs should be unique if multiple PDBs are used in the same workflow to prevent collisions in downstream batch/combiner nodes.
- If you also provide a corresponding FASTA in the workflow, ensure the FASTA sequence ID matches the pdb_id for correct pairing.
- The node expects valid PDB-formatted text; downstream tools may fail if the content is malformed.

## Troubleshooting
- PDB not recognized downstream: Verify the pasted PDB text includes proper records (e.g., ATOM/HETATM) and is not empty.
- Unexpected overwrites or conflicts: Ensure each PDB uses a unique pdb_id throughout the workflow.
- FASTA pairing issues: If a downstream node expects matching IDs, make sure the FASTA sequence ID exactly matches the pdb_id used here.
- Large input paste issues: If UI editing is problematic for very large PDBs, consider loading via a file-reading mechanism upstream and passing the string here.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/LoadPDBNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

