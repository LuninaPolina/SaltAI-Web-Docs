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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">One or more complex structures to evaluate. Each entry should be a named PDB text. Chains in these structures should match the chain identifiers used in the chains input.</td><td style="word-wrap: break-word;">{'complex1.pdb': 'ATOM ...\\nEND', 'complex2.pdb': 'ATOM ...\\nEND'}</td></tr>
<tr><td style="word-wrap: break-word;">chains</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Defines which chains belong to each molecule/partner in the complex. Separate different molecules with semicolons; use commas to group multiple chains into a single molecule. If left empty, selection is auto-handled by the backend.</td><td style="word-wrap: break-word;">A;B or A,B;C</td></tr>
<tr><td style="word-wrap: break-word;">temperature</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Temperature in Celsius used for Kd prediction.</td><td style="word-wrap: break-word;">25</td></tr>
<tr><td style="word-wrap: break-word;">distance_cutoff</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Distance cutoff (Å) to define interfacial contacts.</td><td style="word-wrap: break-word;">5.5</td></tr>
<tr><td style="word-wrap: break-word;">acc_threshold</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Accessibility (relative ASA) threshold for BSA analysis.</td><td style="word-wrap: break-word;">0.05</td></tr>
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
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table with binding metrics per input complex. Columns include binding_affinity, kd, contacts, contact_types, nis_a, nis_c, temperature.</td><td style="word-wrap: break-word;">name,binding_affinity,kd,contacts,contact_types,nis_a,nis_c,temperature\ncomplex1,-9.8,2.3e-07,134,hydrophobic;hydrogen,0.42,0.39,25</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/ProdigyNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

