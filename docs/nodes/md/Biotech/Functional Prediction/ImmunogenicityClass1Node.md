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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| pdb| True| PDB | One or more protein structures to evaluate. Each entry is a named PDB string. | {'design_A': 'ATOM ... END', 'design_B': 'ATOM ... END'} |
| c_allele| True| STRING | HLA Class I allele used for prediction. Determines the binding context for generated peptides. | HLA-A0101 |
| c_window_size| True| INT | Sliding window size (peptide length) used to generate candidate epitopes from the sequence(s). | 9 |
| mode| True| CHOICE ["MOCK", "PROD", "TEST"] | Execution mode: MOCK returns predefined example data, PROD performs full evaluation, TEST runs a faster abbreviated evaluation. | PROD |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| score.csv| CSV | CSV table with immunogenicity/binding scores per generated peptide window and protein. Contains one or more rows per input structure depending on its length and the window size. | protein,peptide,start,end,allele,score
example_protein,SIINFEKL,1,8,HLA-A0101,0.82 |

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

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Functional Prediction/ImmunogenicityClass1Node/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

