# ProteinMPNN

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Generates protein sequences conditioned on backbone structures using ProteinMPNN. Given one or more PDB structures, it samples multiple sequences per target and returns both all sampled sequences and the top-scoring subset. Supports CA-only parsing, soluble-only weights, temperature-controlled sampling, chain selection, and reproducibility via seed.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Sequence Prediction/ProteinMPNNNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have backbone structures (PDBs) and want to design compatible amino acid sequences. Typical workflow: prepare or predict backbones (e.g., via AlphaFold or RFdiffusion), feed the PDBs into ProteinMPNNNode, then evaluate designed sequences downstream. Choose PROD mode for real runs, MOCK for demos, and TEST to quickly validate pipeline wiring with minimal outputs.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary mapping file names to PDB text content representing backbone structures to design against.</td><td style="word-wrap: break-word;">{'design_1.pdb': 'ATOM ...', 'design_2.pdb': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">ca_only</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, parse CA-only structures and use corresponding CA-only models.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">model_name</td><td>True</td><td style="word-wrap: break-word;">CHOICE[v_48_002\|v_48_010\|v_48_020\|v_48_030]</td><td style="word-wrap: break-word;">ProteinMPNN model variant to use.</td><td style="word-wrap: break-word;">v_48_020</td></tr>
<tr><td style="word-wrap: break-word;">use_soluble_model</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, load weights trained on soluble proteins only.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">backbone_noise</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Standard deviation of Gaussian noise added to backbone atoms to promote sequence diversity.</td><td style="word-wrap: break-word;">0.0</td></tr>
<tr><td style="word-wrap: break-word;">num_seq_per_target</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of sequences to generate per input PDB.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">num_best_seq_per_target</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of top-scoring sequences to retain per PDB from the generated set.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">batch_size</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Batch size for inference. Reduce if you encounter GPU memory issues.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">max_length</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum total residue length supported across inputs.</td><td style="word-wrap: break-word;">200000</td></tr>
<tr><td style="word-wrap: break-word;">sampling_temp</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated temperatures controlling sampling diversity. Parsed into a space-separated list for the backend.</td><td style="word-wrap: break-word;">0.1,0.15,0.2,0.25</td></tr>
<tr><td style="word-wrap: break-word;">omit_amino_acids</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated amino acids to forbid during design. Example: A,C to omit alanine and cysteine.</td><td style="word-wrap: break-word;">X</td></tr>
<tr><td style="word-wrap: break-word;">chains_to_design</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated chain IDs to design. If empty, all chains are designed.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed for reproducibility.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">CHOICE[MOCK\|PROD\|TEST]</td><td style="word-wrap: break-word;">Execution mode: PROD runs the actual service, MOCK returns predefined example outputs, TEST minimizes work (e.g., generates 1 sequence) for quick checks.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">seqs.fasta</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">All generated sequences across all input PDBs in FASTA format.</td><td style="word-wrap: break-word;">>design_1\|sample_0\nACDE...\n>design_1\|sample_1\n...\n</td></tr>
<tr><td style="word-wrap: break-word;">best_seqs.fasta</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Top-scoring subset per target (size = num_best_seq_per_target) in FASTA format.</td><td style="word-wrap: break-word;">>design_1\|best_0\nACDE...\n</td></tr>
</tbody>
</table>
</div>

## Important Notes
- CA-only with soluble weights is not available: do not set ca_only and use_soluble_model to true simultaneously.
- CA-only for model v_48_030 is not available; choose a different model when ca_only is true.
- num_best_seq_per_target must be less than or equal to num_seq_per_target.
- sampling_temp and omit_amino_acids are parsed from comma-separated strings; ensure valid numbers for temperatures and valid amino acid letters for omissions.
- In TEST mode, num_seq_per_target is forced to 1 to speed up runs.
- Timeout scales with number of PDBs; very large batches may require longer runtimes.

## Troubleshooting
- Error: 'CA-SolubleMPNN model is not available yet' — Set either ca_only or use_soluble_model to false.
- Error: 'CA-v_48_030 model is not available yet' — Disable ca_only or select another model_name.
- Error: 'num_best_seq_per_target > num_seq_per_target' — Reduce num_best_seq_per_target or increase num_seq_per_target.
- Unexpected sampling behavior — Ensure sampling_temp is numbers separated by commas (e.g., 0.1,0.15).
- Unexpected residues present — Confirm omit_amino_acids uses valid single-letter amino acids separated by commas.
- Out-of-memory or long runtimes — Reduce batch_size, num_seq_per_target, or backbone_noise; use TEST mode to validate pipeline.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Sequence Prediction/ProteinMPNNNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

