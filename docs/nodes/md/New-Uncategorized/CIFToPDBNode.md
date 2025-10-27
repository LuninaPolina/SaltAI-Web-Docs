# CIF To PDB

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts macromolecular CIF (mmCIF) structures into PDB format using BioPython. Accepts a dictionary of named CIF contents and returns a dictionary of PDB strings, preserving the original keys. Skips empty inputs and raises clear errors if parsing or conversion fails.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/CIFToPDBNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have structures in mmCIF format and need PDB outputs for tools or workflows that expect PDB. Typical usage: feed CIF dictionaries produced upstream or loaded externally, convert them here, then pass the PDB results to visualization, sequence extraction, or design nodes.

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
<tr><td style="word-wrap: break-word;">cif</td><td>True</td><td style="word-wrap: break-word;">CIF</td><td style="word-wrap: break-word;">Dictionary mapping structure IDs to CIF text content. Each value must be a valid mmCIF string.</td><td style="word-wrap: break-word;">{"structure_A": "data_struct\n_loop_... (mmCIF content) ..."}</td></tr>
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
<tr><td style="word-wrap: break-word;">structure.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary mapping the same input keys to converted PDB text content. Includes Salt metadata for downstream saving/export.</td><td style="word-wrap: break-word;">{"structure_A": "HEADER ...\nATOM ...\nEND"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Ensure the input is a non-empty dictionary of {name: cif_string}; otherwise the node raises an error.
- Each CIF string must be valid mmCIF text. Malformed or empty content will be skipped or cause a conversion error.
- Output keys mirror input keys, enabling easy alignment with upstream data labeling.
- Conversion uses BioPython (MMCIFParser -> PDBIO). Some mmCIF-specific annotations may not carry over to PDB.
- If all entries are empty or invalid, the node raises an error indicating no structures could be converted.

## Troubleshooting
- Error: "CIF input must be a non-empty dictionary" — Pass a dict, not a single string. Example: {"id": "<cif text>"}.
- Error: "Failed to convert CIF '<name>' to PDB: ..." — Verify the CIF text is valid mmCIF. Try validating or re-exporting the file.
- Issue: Empty output or missing keys — Check for empty string values in the input; empty CIF entries are skipped.
- Error: "No CIF structures could be converted to PDB" — All entries failed or were empty. Provide at least one valid CIF string.
- Unexpected structural differences — PDB format may omit mmCIF-specific metadata. If metadata fidelity is critical, prefer staying in mmCIF or verify post-conversion.
