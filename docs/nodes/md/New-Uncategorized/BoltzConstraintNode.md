# Boltz Constraint Builder

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates constraint objects for Boltz YAML configurations. Supports three constraint types: bond (between specific atoms), pocket (binder chain with target residue contacts), and contact (residue-residue proximity). Accepts multiple constraints at once via semicolon-separated lists and returns a list of constraint dictionaries ready to be combined into Boltz YAML.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzConstraintNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to enforce structural relationships in Boltz predictions, such as atom-atom bonds, binding pocket contacts for a ligand/binder, or residue-residue contacts. Connect its output to a BoltzListCombinerNode (to aggregate multiple constraints) and then to BoltzYAMLCombinerNode along with sequences/templates/properties before running BoltzPredictNode or BoltzPartialDiffusionNode.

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
<tr><td style="word-wrap: break-word;">constraint_type</td><td>True</td><td style="word-wrap: break-word;">["bond", "pocket", "contact"]</td><td style="word-wrap: break-word;">Select the type of constraint to build: bond (atom-atom), pocket (binder chain with residue contacts), or contact (residue-residue).</td><td style="word-wrap: break-word;">pocket</td></tr>
<tr><td style="word-wrap: break-word;">bond_atom1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For bond constraints: semicolon-separated list of first atoms in the pair. Each entry must be chain_id,residue_idx,atom_name.</td><td style="word-wrap: break-word;">A,1,N;B,2,CA</td></tr>
<tr><td style="word-wrap: break-word;">bond_atom2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For bond constraints: semicolon-separated list of second atoms in the pair. Must have the same number of entries as bond_atom1.</td><td style="word-wrap: break-word;">B,1,C;C,2,CB</td></tr>
<tr><td style="word-wrap: break-word;">pocket_binder</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For pocket constraints: binder chain ID (e.g., ligand or binder chain).</td><td style="word-wrap: break-word;">L</td></tr>
<tr><td style="word-wrap: break-word;">pocket_contacts</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For pocket constraints: semicolon-separated list of contact residues as chain_id,residue_idx.</td><td style="word-wrap: break-word;">A,10;A,14;B,22</td></tr>
<tr><td style="word-wrap: break-word;">contact_token1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For contact constraints: semicolon-separated list of first residues as chain_id,residue_idx.</td><td style="word-wrap: break-word;">A,10;A,20;B,30</td></tr>
<tr><td style="word-wrap: break-word;">contact_token2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">For contact constraints: semicolon-separated list of second residues as chain_id,residue_idx. Must match the count in contact_token1.</td><td style="word-wrap: break-word;">B,20;C,30;D,40</td></tr>
<tr><td style="word-wrap: break-word;">max_distance</td><td>False</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Optional maximum distance in Angstroms for pocket/contact constraints. If 0, no limit is included in the output.</td><td style="word-wrap: break-word;">5.0</td></tr>
<tr><td style="word-wrap: break-word;">force</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, adds a potential to enforce the constraint during inference (where supported).</td><td style="word-wrap: break-word;">true</td></tr>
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
<tr><td style="word-wrap: break-word;">constraints</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list of constraint objects suitable for inclusion in Boltz YAML under the constraints key.</td><td style="word-wrap: break-word;">[{"pocket": {"binder": "L", "contacts": [["A", 10], ["A", 14]], "max_distance": 6.0, "force": true}}]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Multiple entries are provided as semicolon-separated values; each entry uses commas to separate fields (e.g., A,10;B,20).
- For bond constraints, both bond_atom1 and bond_atom2 are required and must have the same number of entries; each entry is chain_id,residue_idx,atom_name.
- For contact constraints, both contact_token1 and contact_token2 are required with matching entry counts; each entry is chain_id,residue_idx.
- For pocket constraints, pocket_binder and pocket_contacts are required; pocket_contacts should be semicolon-separated entries of chain_id,residue_idx.
- Residue indices must be integers; invalid formats will raise errors.
- max_distance is only added to the output if greater than 0; force is only added if true.

## Troubleshooting
- Error: "Both bond_atom1 and bond_atom2 are required for bond constraints" — Provide both fields and ensure they are non-empty.
- Error: "Number of bond_atom1 entries (...) must match number of bond_atom2 entries (...)" — Ensure equal counts on both lists.
- Error: "Both contact_token1 and contact_token2 are required for contact constraints" — Provide both fields with non-empty values.
- Error: "Number of contact_token1 entries (...) must match number of contact_token2 entries (...)" — Ensure equal counts for contact pairs.
- Error: "Binder and contacts are required for pocket constraints" — Set pocket_binder and at least one valid contact in pocket_contacts.
- Error: "Invalid ... format" — Use the correct formats: bond entries as chain,residue,atom and contact/pocket entries as chain,residue; separate multiple entries with semicolons.
