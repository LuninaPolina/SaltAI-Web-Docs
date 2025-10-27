# Immunogenicity MHC 2

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates potential MHC class II immunogenicity of one or more protein structures by scanning sequences with a sliding peptide window and scoring predicted binding for a specified MHC II allele. Returns a CSV table with scores per protein/peptide window. Supports MOCK (precomputed), PROD (service-backed), and TEST (reduced workload) modes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/ImmunogenicityMHC2Node.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to assess peptide-MHC class II binding propensity from designed or predicted protein structures. Provide one or more PDBs, choose the target MHC II allele and the peptide window size (typical 15-mers), and run in PROD for full evaluation. Integrate after structure generation/folding steps to filter designs for lower immunogenicity risk or to compare designs across alleles.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Protein structure(s) to evaluate. Accepts one or more PDB entries (commonly a mapping of names to PDB contents).</td><td style="word-wrap: break-word;">{"design_A": "PDB_CONTENT...", "design_B": "PDB_CONTENT..."}</td></tr>
<tr><td style="word-wrap: break-word;">allele_name</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">MHC class II allele for which peptide binding/immunogenicity is predicted.</td><td style="word-wrap: break-word;">DRB1*01:01</td></tr>
<tr><td style="word-wrap: break-word;">window_size</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Sliding peptide window size used to generate peptides from the sequence for scoring. Must be between 11 and 30.</td><td style="word-wrap: break-word;">15</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">ENUM[MOCK, PROD, TEST]</td><td style="word-wrap: break-word;">Execution mode. MOCK returns predefined example outputs; PROD performs the full evaluation; TEST limits workload for faster runs (e.g., first structure only).</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table with immunogenicity/binding scores computed for each input protein and its peptide windows.</td><td style="word-wrap: break-word;">protein,peptide_start,peptide_end,allele,window_size,score protein1,1,15,DRB1*01:01,15,0.123 protein1,2,16,DRB1*01:01,15,0.087</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Window size constraints: valid range is 11 to 30; values outside this range are not accepted.
- Mode behavior: TEST mode limits processing to the first provided structure to speed up evaluation; MOCK mode returns canned results for demonstration.
- Multiple structures are supported; processing time scales with the number of PDB entries.
- Ensure the provided allele name matches expected MHC II notation (for example, DRB1*01:01).
- Input PDBs should contain valid sequences; malformed structures or missing sequence data can lead to empty or incomplete scoring.
- Output is a CSV string suitable for downstream filtering, visualization, or merging with other evaluation metrics.

## Troubleshooting
- Scores missing or CSV empty: Verify PDB inputs contain valid, parseable sequences; confirm window_size is within [11, 30].
- Unexpected allele errors or no predictions: Check allele_name formatting (e.g., DRB1*XX:XX) and use commonly supported alleles.
- Only one protein evaluated in TEST mode: This is expected; switch to PROD to process all inputs.
- Results look identical across runs in MOCK mode: This is expected; switch to PROD for real evaluations.
- If downstream tools cannot parse the output: Confirm you passed the CSV string output to the correct input field expecting CSV data.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/ImmunogenicityMHC2Node/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

