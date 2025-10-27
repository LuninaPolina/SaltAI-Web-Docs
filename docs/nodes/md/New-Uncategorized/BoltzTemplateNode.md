# Boltz Template Builder

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates template entries for Boltz YAML configurations from a provided PDB structure. Supports selecting specific chain IDs, mapping them to template IDs, and optionally enforcing the template or applying a distance threshold.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzTemplateNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want to guide Boltz predictions with a known structure (PDB). Provide the PDB content, optionally select which chains to template, and then pass the resulting templates list into Boltz List Combiner and finally into Boltz YAML Combiner along with sequences (and optionally constraints/properties).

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
<tr><td style="word-wrap: break-word;">structure_content</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">PDB structure content to use as a template. Expects a mapping of filename to file text content; the first entry will be used.</td><td style="word-wrap: break-word;">{'my_structure.pdb': 'ATOM  ... PDB CONTENT ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">chain_ids</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated chain IDs from the PDB to include in the template. Single value becomes a single chain_id; multiple values become a list.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">template_ids</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated template chain IDs to map onto the selected chain_ids. Must match the number of chain_ids to be applied.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">force</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, adds a force flag to enforce the template during prediction.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">threshold</td><td>False</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Distance threshold in Angstroms for template application. Only included if > 0.</td><td style="word-wrap: break-word;">5.0</td></tr>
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
<tr><td style="word-wrap: break-word;">templates</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list containing one template object ready to be combined into a Boltz YAML. Each object includes the PDB data and optional chain_id/template_id/force/threshold fields.</td><td style="word-wrap: break-word;">[{'pdb': 'ATOM ... END', 'chain_id': ['A', 'B'], 'template_id': ['A', 'B'], 'force': True, 'threshold': 5.0}]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Structure content must be a non-empty mapping (e.g., {filename: content}); only the first entry is used.
- If chain_ids is provided, it is added as a single value or a list depending on count.
- template_ids is only applied if its count exactly matches chain_ids; mismatches are ignored with a warning.
- threshold is added only when greater than 0; a value of 0 means no threshold.
- The output is a list of templates, even when only one template is produced.

## Troubleshooting
- Error: 'Structure content is required' – Provide a PDB mapping object with at least one entry.
- Error: 'Structure file content cannot be empty' – Ensure the selected PDB text is not empty or whitespace.
- Template IDs not appearing – Confirm the number of template_ids provided matches the number of chain_ids.
- Unexpected chains templated – Verify the chain_ids string is correct and comma-separated without extra spaces.
