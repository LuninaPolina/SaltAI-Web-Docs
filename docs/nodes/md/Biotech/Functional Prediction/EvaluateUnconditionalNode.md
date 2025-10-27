# Evaluate Unconditional

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates one or more generated protein structures against a set of predicted foldings and selects the best folding per protein. Produces a PDB bundle with the best-scoring folding(s) and a CSV table of evaluation metrics (pst, rmsd, pae, plddt). Supports different modes for quick testing, production runs, and mock outputs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/EvaluateUnconditionalNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after you have generated candidate protein structures and obtained their foldings (e.g., from a folding/prediction pipeline). Feed the generated structures and the available foldings to compute quality metrics and automatically pick the best folding for each protein. Integrate it before downstream selection, reporting, or docking steps.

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
<tr><td style="word-wrap: break-word;">generation_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A mapping of protein names to their generated PDB contents to be evaluated.</td><td style="word-wrap: break-word;">{'proteinA': 'ATOM ... END', 'proteinB': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">folding_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A mapping of protein names to candidate folding PDB contents that the generated proteins will be evaluated against.</td><td style="word-wrap: break-word;">{'proteinA_ranked_0': 'ATOM ... END', 'proteinA_ranked_1': 'ATOM ... END', 'proteinB_ranked_0': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Run mode. PROD runs the full evaluation service, TEST uses minimal parameters for quick checks, MOCK returns predefined example results.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">best_folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A mapping of protein names to the single best-scoring folding PDB for each protein.</td><td style="word-wrap: break-word;">{'proteinA': 'ATOM ... END', 'proteinB': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV text with one row per evaluated protein, including metrics such as pst, rmsd, pae, and plddt.</td><td style="word-wrap: break-word;">name,pst,rmsd,pae,plddt proteinA,0.85,1.9,3.2,92.1 proteinB,0.78,2.4,4.1,88.5</td></tr>
</tbody>
</table>
</div>

## Important Notes
- In TEST mode, evaluation is intentionally limited to a minimal subset (e.g., the first structure) to speed up quick checks.
- In MOCK mode, results are generated from predefined data and do not reflect your actual inputs.
- Runtime and resource usage scale with the number of proteins provided; large batches may take longer.
- Inputs should be dictionaries mapping a readable structure name to its PDB content.

## Troubleshooting
- If outputs are empty or missing rows, verify that both generation_pdb and folding_pdb contain at least one entry and that names are consistent.
- If the node takes too long or times out with large inputs, try reducing the number of structures or running in TEST mode to validate your wiring.
- If you receive mock-looking results, confirm that mode is set to PROD and not MOCK.
- If metric columns are missing or malformed in the CSV, ensure that the upstream folding step produced valid PDBs and that inputs are correctly mapped by name.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/EvaluateUnconditionalNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

