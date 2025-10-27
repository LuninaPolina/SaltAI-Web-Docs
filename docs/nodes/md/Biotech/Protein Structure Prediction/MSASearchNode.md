# MSA Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs multiple sequence alignment (MSA) searches for one or more protein sequences provided in FASTA format. It supports different database presets (toy, reduced, full) and modes (MOCK, PROD, TEST). In PROD, it queries a combined MSA search service and returns results in A3M format per sequence.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/MSASearchNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node as the first step in an Alphafold or Boltz-style structure prediction workflow to generate MSAs. Provide a FASTA with one or more sequences; the node splits them and runs an MSA search for each. Choose db_preset based on desired speed/coverage and mode based on environment (use TEST for quick checks, PROD for real runs). Feed the resulting A3M dict into downstream folding nodes.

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
<tr><td style="word-wrap: break-word;">fasta</td><td>True</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">FASTA-formatted sequences to search. If multiple sequences are included, each record is processed separately and results keyed by the record ID.</td><td style="word-wrap: break-word;">>seqA MEEPQSDPSV... >seqB GSSHHHHHHSS... </td></tr>
<tr><td style="word-wrap: break-word;">db_preset</td><td>True</td><td style="word-wrap: break-word;">ENUM[alphafold_toy_dataset\|alphafold_reduced_dataset\|alphafold_full_dataset]</td><td style="word-wrap: break-word;">Database preset for MSA search. Toy uses a small dataset for fast debugging; Reduced uses a smaller version of large databases for speed; Full uses all data for best coverage.</td><td style="word-wrap: break-word;">alphafold_reduced_dataset</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">ENUM[MOCK\|PROD\|TEST]</td><td style="word-wrap: break-word;">Execution mode. MOCK returns predefined mock results; PROD runs the actual MSA search service; TEST forces the toy dataset and parameters for quick validation.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">msa.a3m</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Dictionary mapping each input sequence ID to its A3M MSA content.</td><td style="word-wrap: break-word;">{'seqA': '>\nSEQ\nMEEPQ...\n>\nHIT1\n---PQ...\n', 'seqB': '>\nSEQ\nGSSHH...\n'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Selecting larger databases increases runtime substantially; expect significantly longer execution for the full dataset.
- In TEST mode, the node overrides db_preset to the toy dataset to run quickly.
- The input FASTA can contain multiple sequences; output is a dict keyed by each FASTA record ID.
- Output A3M is suitable for direct input to downstream folding nodes such as Alphafold or Boltz.
- MOCK mode returns fixed, precomputed results intended only for validation/testing flows.

## Troubleshooting
- If the node times out in PROD, try reducing the number of input sequences or choose a smaller db_preset (toy or reduced).
- If output is empty for a sequence, verify the FASTA formatting (unique headers, valid amino acid characters) and try a smaller database first.
- If MOCK mode fails, ensure the mock data file is available in the environment or switch to TEST/PROD.
- If TEST mode still runs slowly, confirm that db_preset was overridden to alphafold_toy_dataset and reduce the number of sequences.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Structure Prediction/MSASearchNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

