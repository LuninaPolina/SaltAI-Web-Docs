# PDB To CIF

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts one or more PDB structures to CIF (mmCIF) format. Accepts a dictionary of PDB name to PDB content and returns a matching dictionary in CIF format. The node also attempts to normalize chain/entity mappings to improve downstream compatibility.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/PDBToCIFNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have protein structures in PDB format and need them in CIF (mmCIF) format for tools or workflows that require CIF. It fits naturally after nodes that generate or filter PDBs (e.g., chain extraction or fixing steps) and before any CIF-based processing. Supports batch conversion by passing multiple structures in one dictionary.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of PDB structures to convert, where keys are structure identifiers and values are PDB file contents as strings.</td><td style="word-wrap: break-word;">{"example_structure": "ATOM      1  N   MET A   1 ... END"}</td></tr>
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
<tr><td style="word-wrap: break-word;">structure.cif</td><td style="word-wrap: break-word;">CIF</td><td style="word-wrap: break-word;">Dictionary of CIF structures keyed by the same names as the input. Each value is the CIF content as a string.</td><td style="word-wrap: break-word;">{"example_structure": "data_template\n_loop\n_atom_site.id ..."}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node requires BioPython support for PDB/CIF handling to be available in the environment.
- Input must be a non-empty dictionary mapping names to valid PDB strings; empty or malformed inputs will raise an error.
- The node attempts to improve chain/entity consistency for better mmCIF compliance, but complex cases may still require manual review.
- Large or numerous structures may increase processing time due to format parsing and conversion.
- Output preserves input keys, allowing straightforward mapping between PDB and CIF results.

## Troubleshooting
- Conversion failed: Ensure each dictionary value is a valid, non-empty PDB string and that the input is a dictionary, not a single string.
- Missing or incorrect chains in output: Verify the input PDB contains protein chains and is not truncated or incomplete.
- Unexpected CIF formatting: Some structures may produce CIFs with minimal metadata; consider validating with third-party CIF validators if a downstream tool complains.
- Performance issues with large inputs: Try processing fewer structures at a time or simplify inputs (e.g., remove non-protein content) before conversion.
