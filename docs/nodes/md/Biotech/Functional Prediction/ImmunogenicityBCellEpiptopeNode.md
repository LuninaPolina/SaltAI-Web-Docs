# Immunogenicity B-Cell Epiptope

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates B-cell epitope immunogenicity for one or more protein structures. It slides a window across the protein sequence derived from input PDBs and scores potential B-cell epitopes, returning a CSV summary. Supports MOCK, PROD, and TEST modes for flexible execution.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/ImmunogenicityBCellEpiptopeNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after you have generated or loaded protein structures (PDB) and want to assess potential B-cell epitope immunogenicity along their sequences. Typical workflows include protein design and screening pipelines where immunogenicity needs to be evaluated alongside folding, docking, or other property assessments.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">One or more protein structures to evaluate (mapping of names to PDB contents).</td><td style="word-wrap: break-word;">{'candidate_A': 'ATOM ...\nEND\n', 'candidate_B': 'ATOM ...\nEND\n'}</td></tr>
<tr><td style="word-wrap: break-word;">window_size</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Sliding window length used to generate peptides for B-cell epitope scoring.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">MOCK\|PROD\|TEST</td><td style="word-wrap: break-word;">Execution mode: MOCK uses predefined data, PROD calls the live service, TEST minimizes inputs for quick checks.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table of B-cell epitope immunogenicity scores for the provided structures.</td><td style="word-wrap: break-word;">protein,position,window_size,score candidate_A,5,10,0.72 candidate_A,6,10,0.68 candidate_B,5,10,0.64</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Modes**: MOCK returns canned results; PROD runs the actual service; TEST restricts evaluation (e.g., only the first structure is processed) to finish faster.
- **Windowing**: Scores are computed over sliding peptide windows along the sequence parsed from PDBs; choose a window_size appropriate for B-cell epitope prediction.
- **Multiple inputs**: You can pass multiple PDB structures; runtime and timeout scale with the number of structures.
- **Timeout behavior**: The node uses an internal timeout proportional to the number of PDBs (per-structure scaling).
- **Input validation**: window_size must be >= 1; ensure PDB contents are valid and parsable.
- **Output format**: Results are returned as a CSV string suitable for downstream filtering, ranking, or visualization.

## Troubleshooting
- **Empty or missing CSV output**: Verify PDB inputs are valid and non-empty. In TEST mode, only the first structure is processed; switch to PROD to evaluate all.
- **Unexpectedly short runtime or few rows**: You may be in TEST mode; set mode to PROD to run full evaluation.
- **Invalid window_size error**: Ensure window_size is an integer >= 1.
- **Long runtimes/timeouts**: Reduce the number of input structures or run in TEST mode to confirm setup, then scale up. Also verify network/service availability for PROD mode.
- **MOCK results not matching inputs**: MOCK mode uses predefined data for demonstration; switch to PROD for real predictions.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/ImmunogenicityBCellEpiptopeNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

