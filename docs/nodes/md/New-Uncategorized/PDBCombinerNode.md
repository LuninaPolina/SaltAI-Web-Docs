# PDBCombinerNode

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Combines up to five PDB dictionaries into a single PDB dictionary. Optionally prefixes chain/entry IDs per input to avoid collisions (e.g., PDB1_, PDB2_), and guarantees unique keys by appending numeric suffixes when duplicates are detected.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/PDBCombinerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to merge multiple PDB inputs (each a dictionary of IDs to PDB content) into one consolidated structure dictionary before downstream modeling or analysis. It is particularly useful when aggregating chains or structures from different sources, ensuring key uniqueness via optional prefixing or automatic de-duplication.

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
<tr><td style="word-wrap: break-word;">pdb_1</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">First PDB dictionary to include. Keys are IDs (e.g., chain or structure identifiers), values are PDB content strings.</td><td style="word-wrap: break-word;">{'A': 'ATOM ...', 'B': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">pdb_2</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Second PDB dictionary to include.</td><td style="word-wrap: break-word;">{'A': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">pdb_3</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Third PDB dictionary to include.</td><td style="word-wrap: break-word;">{'X': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">pdb_4</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Fourth PDB dictionary to include.</td><td style="word-wrap: break-word;">{'L': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">pdb_5</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Fifth PDB dictionary to include.</td><td style="word-wrap: break-word;">{'M': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">prefix_chains</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, prefixes all keys from each input with PDB{i}_ (e.g., PDB1_, PDB2_) to avoid collisions. If false, original keys are used and duplicates will be auto-suffixed numerically.</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">combined_pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A single PDB dictionary containing all keys and PDB strings from the provided inputs, with unique keys ensured by prefixing and/or numeric suffixing.</td><td style="word-wrap: break-word;">{'PDB1_A': 'ATOM ...', 'PDB2_A': 'ATOM ...', 'B': 'ATOM ...'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- At least one PDB input is required; otherwise the node raises an error.
- When prefix_chains is true, keys from each input are prefixed with PDB{i}_ (i = 1..5). If a prefixed key still collides, a numeric suffix (_1, _2, ...) is appended.
- When prefix_chains is false, original keys are kept, but any collisions are automatically resolved by appending a numeric suffix; a warning is emitted for visibility.
- Inputs must be dictionaries mapping IDs to PDB content strings. Non-dictionary or empty inputs are ignored.
- Key order and naming are determined by input order (pdb_1 to pdb_5) and the prefix/suffix rules.

## Troubleshooting
- Error: 'At least one PDB input is required' — Provide at least one non-empty PDB input (e.g., set pdb_1).
- Unexpected key overwrites or merges — Enable prefix_chains to systematically separate keys per input (PDB1_, PDB2_, ...).
- Duplicate key warnings — Either enable prefix_chains or ensure unique keys in each input; duplicates are auto-suffixed but warnings indicate potential ambiguity.
- Downstream node rejects format — Confirm inputs/outputs are PDB dictionaries of {id: pdb_string}; ensure each value is a valid PDB string.
