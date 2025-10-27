# PDB Chain Extractor

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Extracts specific chain(s) from one or more PDB structures. Given a dictionary of PDBs and a comma-separated list of chain IDs, it returns new PDBs that contain only ATOM/HETATM records for the requested chains while preserving relevant header/annotation lines and appending an END record.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/PDBChainExtractorNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to focus downstream analysis on particular chains (e.g., isolate a receptor chain from a complex before modeling, design, or conversion steps). Connect a PDB dictionary input (e.g., from Load PDB or a combiner) and specify chain IDs like A or A,B to produce a filtered PDB set suitable for visualization, sequence extraction, or format conversion.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of PDB structures to process, keyed by PDB ID/name. Each value is the PDB file content as a string.</td><td style="word-wrap: break-word;">{"my_complex": "HEADER...\nATOM ... A ...\nATOM ... B ...\nEND"}</td></tr>
<tr><td style="word-wrap: break-word;">chains</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of chain IDs to keep. Spaces are ignored and IDs are case-insensitive. Each ID must be a single alphanumeric character.</td><td style="word-wrap: break-word;">A,B</td></tr>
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
<tr><td style="word-wrap: break-word;">filtered_pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of filtered PDB structures (same keys as input) that include only the specified chains.</td><td style="word-wrap: break-word;">{"my_complex": "HEADER...\nATOM ... A ...\nATOM ... A ...\nEND"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Chains input must contain single alphanumeric IDs (e.g., A or B); multi-character IDs are rejected.
- Chain parsing is flexible: accepts formats like "A", "A,B", "A, B", or "A,   B"; spaces are ignored and IDs are treated case-insensitively.
- If none of the requested chains are found in a PDB, the node raises an error that includes the available chains detected in that structure.
- The node preserves many non-coordinate records (e.g., HEADER, TITLE, REMARK, SEQRES, HELIX, SHEET, CRYST1) and includes only ATOM/HETATM for the requested chains, then appends an END line.
- Input and output are batch-friendly: the PDB input is a dict of {pdb_id: pdb_string} and the output mirrors this structure, carrying Salt metadata for downstream saving/export nodes.

## Troubleshooting
- Error: "Chains parameter cannot be empty" – Provide at least one chain ID (e.g., A).
- Error: "Invalid chain ID '...'" – Ensure each chain ID is a single alphanumeric character (e.g., A, B, 1).
- Error: "No atoms found for chains [...]" – Double-check the chain letters in your input. The message lists available chains detected in the PDB.
- Unexpected empty output for a key – Verify that the input PDB content for that key is non-empty and contains ATOM/HETATM records for the requested chains.
- Downstream node complains about format – Ensure your chains list is correctly formatted (comma-separated) and that you connected the filtered_pdb output (type PDB) to compatible nodes.
