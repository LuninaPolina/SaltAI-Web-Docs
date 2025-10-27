# Evaluate Unconditional Initial Guess

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates generated protein structures against provided foldings, incorporating an initial-guess scoring table to assess prediction quality. Returns the best folding per input and a CSV table of evaluation metrics (pst, rmsd, pae, plddt). Supports MOCK, PROD, and TEST modes, with TEST limiting inputs for faster runs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/EvaluateUnconditionalInitialGuessNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after running an Alphafold Initial Guess step. Provide the generated protein PDBs, the corresponding folding PDBs to evaluate against, and the score.sc content from the initial guess run. In typical workflows, this helps select the best folding per candidate and obtain a scored summary for downstream selection or filtering.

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
<tr><td style="word-wrap: break-word;">generation_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of generated protein structures to evaluate. Keys are identifiers; values are PDB file contents.</td><td style="word-wrap: break-word;">{"candidate_1": "MODEL ... ENDMDL", "candidate_2": "MODEL ... ENDMDL"}</td></tr>
<tr><td style="word-wrap: break-word;">folding_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of folding results to evaluate against. Keys are identifiers; values are PDB file contents.</td><td style="word-wrap: break-word;">{"candidate_1_r1": "MODEL ... ENDMDL", "candidate_2_r1": "MODEL ... ENDMDL"}</td></tr>
<tr><td style="word-wrap: break-word;">initial_guess_score</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Content of the score table produced by the Alphafold Initial Guess step (score.sc). Used to evaluate and contextualize initial guess predictions.</td><td style="word-wrap: break-word;">"target model ptm plddt ...\nseq1 1 0.73 83.4 ...\n..."</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>False</td><td style="word-wrap: break-word;">["MOCK", "PROD", "TEST"]</td><td style="word-wrap: break-word;">Execution mode. MOCK returns predefined sample outputs, PROD calls the service, TEST uses minimal inputs for quick testing.</td><td style="word-wrap: break-word;">"PROD"</td></tr>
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
<tr><td style="word-wrap: break-word;">best_folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary mapping each evaluated input to its best predicted folding (PDB contents).</td><td style="word-wrap: break-word;">{"candidate_1": "MODEL ... ENDMDL", "candidate_2": "MODEL ... ENDMDL"}</td></tr>
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV string with evaluation metrics for the foldings (e.g., pst, rmsd, pae, plddt).</td><td style="word-wrap: break-word;">"name,pst,rmsd,pae,plddt\ncandidate_1,0.85,1.9,4.2,89.1\ncandidate_2,0.81,2.3,4.8,87.5"</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Mode defaults to PROD; use MOCK for quick demos and TEST to limit processing to the first structures for faster iteration.
- The initial_guess_score must be the score.sc output from the Alphafold Initial Guess step; providing other formats may cause failures.
- Timeout scales with the number of generated structures (approximately 300 seconds per entry). Large batches may require longer waits.
- Input PDBs are passed as dictionaries of name -> PDB content; ensure names are unique and contents are valid PDB text.
- In TEST mode, only the first entry from generation_pdb and folding_pdb is processed to speed up runs.

## Troubleshooting
- If processing stalls or times out, reduce batch size, switch to TEST mode, or increase any external service timeouts if configurable.
- If outputs are empty or missing rows, verify that generation_pdb and folding_pdb dictionaries are non-empty and contain valid PDB text.
- If you see format errors related to initial_guess_score, confirm you passed the raw contents of score.sc (not a file path or parsed object).
- Unexpected identifiers in the output may stem from input naming; keep consistent, descriptive keys for your PDB dictionaries.
