# Prodigy

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Estimates binding affinity and dissociation constant (Kd) for protein–protein complexes from PDB structures. It computes interface contacts and buried surface area (BSA)-related features using customizable chain selection, distance cutoff, and accessibility threshold, and returns a CSV with per-structure scores.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/ProdigyNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to score predicted or docked complexes (e.g., after Alphafold-Multimer or docking with Haddock). Provide one or more complex PDBs and specify which chains belong to each binding partner using the chains field. Adjust temperature (C), distance cutoff for interfacial contacts, and accessibility threshold as needed. The node can batch-score multiple PDBs and returns a consolidated CSV of binding metrics.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| pdb| True| PDB | One or more complex structures to evaluate. Each entry should be a named PDB text. Chains in these structures should match the chain identifiers used in the chains input. | {'complex1.pdb': 'ATOM ...\\nEND', 'complex2.pdb': 'ATOM ...\\nEND'} |
| chains| True| STRING | Defines which chains belong to each molecule/partner in the complex. Separate different molecules with semicolons; use commas to group multiple chains into a single molecule. If left empty, selection is auto-handled by the backend. | A;B or A,B;C |
| temperature| True| INT | Temperature in Celsius used for Kd prediction. | 25 |
| distance_cutoff| True| FLOAT | Distance cutoff (Å) to define interfacial contacts. | 5.5 |
| acc_threshold| True| FLOAT | Accessibility (relative ASA) threshold for BSA analysis. | 0.05 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| score.csv| CSV | CSV table with binding metrics per input complex. Columns include binding_affinity, kd, contacts, contact_types, nis_a, nis_c, temperature. | name,binding_affinity,kd,contacts,contact_types,nis_a,nis_c,temperature\ncomplex1,-9.8,2.3e-07,134,hydrophobic;hydrogen,0.42,0.39,25 |

## Important Notes
- Chain selection syntax: separate molecules with semicolons and group chains within a molecule with commas (e.g., A;B or A,B;C).
- If chains is left empty, the service may infer interfaces automatically; explicit selection is recommended for multi-chain inputs.
- Inputs can include multiple PDBs; processing time scales with the number of structures.
- Temperature is in Celsius and affects Kd estimation.
- Distance cutoff controls how interface contacts are counted; acc_threshold affects accessibility/BSA-derived metrics.
- Ensure chain identifiers in the chains input exist in the provided PDB(s).

## Troubleshooting
- Scores are missing or unreasonable: verify that chains correctly map to actual chain IDs in the PDB and that partners are separated properly (e.g., A;B).
- Service timeout or long runtime: reduce the number of PDBs per run or simplify inputs; large complexes increase computation time.
- Empty or invalid chains string: provide a valid selection (e.g., A;B) to avoid incorrect partner assignment.
- Invalid PDB formatting: ensure PDB text is complete and properly formatted, including correct chain identifiers.
- Unit confusion: confirm temperature is in Celsius and distance_cutoff is in angstroms.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Functional Prediction/ProdigyNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

