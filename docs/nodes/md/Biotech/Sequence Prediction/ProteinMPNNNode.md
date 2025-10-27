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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| pdb| True| PDB | Dictionary mapping file names to PDB text content representing backbone structures to design against. | {'design_1.pdb': 'ATOM ...', 'design_2.pdb': 'ATOM ...'} |
| ca_only| True| BOOLEAN | If true, parse CA-only structures and use corresponding CA-only models. | False |
| model_name| True| CHOICE[v_48_002|v_48_010|v_48_020|v_48_030] | ProteinMPNN model variant to use. | v_48_020 |
| use_soluble_model| True| BOOLEAN | If true, load weights trained on soluble proteins only. | False |
| backbone_noise| True| FLOAT | Standard deviation of Gaussian noise added to backbone atoms to promote sequence diversity. | 0.0 |
| num_seq_per_target| True| INT | Number of sequences to generate per input PDB. | 10 |
| num_best_seq_per_target| True| INT | Number of top-scoring sequences to retain per PDB from the generated set. | 1 |
| batch_size| True| INT | Batch size for inference. Reduce if you encounter GPU memory issues. | 1 |
| max_length| True| INT | Maximum total residue length supported across inputs. | 200000 |
| sampling_temp| True| STRING | Comma-separated temperatures controlling sampling diversity. Parsed into a space-separated list for the backend. | 0.1,0.15,0.2,0.25 |
| omit_amino_acids| True| STRING | Comma-separated amino acids to forbid during design. Example: A,C to omit alanine and cysteine. | X |
| chains_to_design| True| STRING | Comma-separated chain IDs to design. If empty, all chains are designed. | A,B |
| seed| True| INT | Base random seed for reproducibility. | 42 |
| mode| True| CHOICE[MOCK|PROD|TEST] | Execution mode: PROD runs the actual service, MOCK returns predefined example outputs, TEST minimizes work (e.g., generates 1 sequence) for quick checks. | PROD |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| seqs.fasta| FASTA | All generated sequences across all input PDBs in FASTA format. | >design_1|sample_0\nACDE...\n>design_1|sample_1\n...\n |
| best_seqs.fasta| FASTA | Top-scoring subset per target (size = num_best_seq_per_target) in FASTA format. | >design_1|best_0\nACDE...\n |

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

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Sequence Prediction/ProteinMPNNNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

