# Immunogenicity Class 1

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates potential MHC Class I immunogenicity of protein structures. It generates peptide windows from the input structures and predicts binding/immunogenicity for a specified HLA Class I allele, returning a CSV of scores. Supports operational modes to use mock data, production scoring, or a fast test configuration.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/ImmunogenicityClass1Node.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to screen designed or predicted protein structures for potential T-cell epitopes presented by MHC Class I. Provide one or more PDB structures, select the target HLA Class I allele, and set the peptide window length (typically 8–11). Integrate after structure generation/folding to prioritize sequences with lower immunogenicity risk for a given allele.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">One or more protein structures to evaluate. Each entry is a named PDB string.</td><td style="word-wrap: break-word;">{'design_A': 'ATOM ... END', 'design_B': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">c_allele</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">HLA Class I allele used for prediction. Determines the binding context for generated peptides.</td><td style="word-wrap: break-word;">HLA-A0101</td></tr>
<tr><td style="word-wrap: break-word;">c_window_size</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Sliding window size (peptide length) used to generate candidate epitopes from the sequence(s).</td><td style="word-wrap: break-word;">9</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">CHOICE ["MOCK", "PROD", "TEST"]</td><td style="word-wrap: break-word;">Execution mode: MOCK returns predefined example data, PROD performs full evaluation, TEST runs a faster abbreviated evaluation.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table with immunogenicity/binding scores per generated peptide window and protein. Contains one or more rows per input structure depending on its length and the window size.</td><td style="word-wrap: break-word;">protein,peptide,start,end,allele,score example_protein,SIINFEKL,1,8,HLA-A0101,0.82</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Allele format must be valid for MHC Class I (example: HLA-A0101).
- Window size controls peptide length; choose values typical for Class I (e.g., 8–11).
- In TEST mode, evaluation is abbreviated (e.g., smaller window and/or first structure only) to speed up iteration.
- Output may include multiple rows per protein (one per sliding window peptide that was evaluated).
- Run time scales with the number of proteins and sequence length (more windows = more scoring).

## Troubleshooting
- If output CSV is empty or missing expected rows, verify the protein sequence length is at least the chosen window size.
- If you see errors related to allele names, ensure the allele string is correctly formatted and supported (e.g., HLA-A0101).
- If processing is slow or times out, reduce the number of input structures, decrease window size, or use TEST mode to validate setup.
- If scores look duplicated or mismatched to protein names, ensure each PDB entry has a unique name and correct content.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/ImmunogenicityClass1Node/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

