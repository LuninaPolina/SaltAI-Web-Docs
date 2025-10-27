# BatchPDBNode

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Combines multiple PDB inputs into a single batch. Each input can be either a single PDB or a pre-batched dictionary of PDBs. The node merges all provided PDBs into one dictionary, enforcing unique IDs across the batch.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/BatchPDBNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to aggregate multiple PDB structures into a single batched output for downstream processing (e.g., visualization, analysis, or modeling). Start by connecting pdb_1, then additional inputs (pdb_2 to pdb_31) will become available sequentially as you connect the previous one.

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
<tr><td style="word-wrap: break-word;">pdb_1</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">First PDB input to add to the batch. Accepts a single PDB or a batch dict mapping pdb_id to PDB content.</td><td style="word-wrap: break-word;">{"proteinA":"<pdb content>"}</td></tr>
<tr><td style="word-wrap: break-word;">pdb_2 ... pdb_31</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Additional PDB inputs that appear sequentially after the previous input is connected. Each accepts a single PDB or a batch dict.</td><td style="word-wrap: break-word;">{"proteinB":"<pdb content>", "proteinC":"<pdb content>"}</td></tr>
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
<tr><td style="word-wrap: break-word;">structure.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A single merged batch of PDBs represented as a dictionary mapping pdb_id to PDB content.</td><td style="word-wrap: break-word;">{"proteinA":"<pdb content>", "proteinB":"<pdb content>"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Each PDB entry in the final batch must have a unique pdb_id; duplicates will cause an error.
- Inputs appear progressively: pdb_2 becomes available after connecting pdb_1, pdb_3 after pdb_2, and so on, up to pdb_31.
- Each input can be either a single PDB or an already-batched dictionary of multiple PDBs.
- Output is a consolidated dictionary suitable for downstream nodes expecting batched PDBs.

## Troubleshooting
- Duplicate ID error: If you see an error about a repeating pdb_id, ensure all input PDB dictionaries use unique keys across all connected inputs.
- Hidden inputs not visible: Additional inputs (pdb_2, pdb_3, ...) appear only after the previous one is connected.
- Type mismatch: Ensure each connected input is of type PDB (a dict of {pdb_id: pdb_string}). If passing raw strings, first wrap them using a node that produces PDB type (e.g., LoadPDBNode).

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/BatchPDBNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

