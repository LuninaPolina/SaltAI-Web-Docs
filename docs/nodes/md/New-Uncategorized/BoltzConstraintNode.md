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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| constraint_type| True| ["bond", "pocket", "contact"] | Select the type of constraint to build: bond (atom-atom), pocket (binder chain with residue contacts), or contact (residue-residue). | pocket |
| bond_atom1| False| STRING | For bond constraints: semicolon-separated list of first atoms in the pair. Each entry must be chain_id,residue_idx,atom_name. | A,1,N;B,2,CA |
| bond_atom2| False| STRING | For bond constraints: semicolon-separated list of second atoms in the pair. Must have the same number of entries as bond_atom1. | B,1,C;C,2,CB |
| pocket_binder| False| STRING | For pocket constraints: binder chain ID (e.g., ligand or binder chain). | L |
| pocket_contacts| False| STRING | For pocket constraints: semicolon-separated list of contact residues as chain_id,residue_idx. | A,10;A,14;B,22 |
| contact_token1| False| STRING | For contact constraints: semicolon-separated list of first residues as chain_id,residue_idx. | A,10;A,20;B,30 |
| contact_token2| False| STRING | For contact constraints: semicolon-separated list of second residues as chain_id,residue_idx. Must match the count in contact_token1. | B,20;C,30;D,40 |
| max_distance| False| FLOAT | Optional maximum distance in Angstroms for pocket/contact constraints. If 0, no limit is included in the output. | 5.0 |
| force| False| BOOLEAN | If true, adds a potential to enforce the constraint during inference (where supported). | true |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| constraints| * | A list of constraint objects suitable for inclusion in Boltz YAML under the constraints key. | [{"pocket": {"binder": "L", "contacts": [["A", 10], ["A", 14]], "max_distance": 6.0, "force": true}}] |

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
