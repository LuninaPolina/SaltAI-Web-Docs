# Alphafold

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs AlphaFold protein structure prediction from precomputed MSA inputs (A3M). It can optionally search templates, select among AlphaFold model presets, and control which models are evaluated. Returns ranked PDB structures as a dictionary keyed by sequence ID and rank.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/AlphafoldNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after generating A3M MSAs (e.g., with MSA Search) to predict 3D protein structures. Provide one or more A3M entries keyed by sequence IDs; the node will combine features, run AlphaFold inference, and output ranked PDBs. Choose model preset and optionally disable specific model indices for speed or testing.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a3m| True| A3M | Dictionary mapping sequence IDs to A3M-formatted MSA content for each sequence to fold. | {'seq1': '>query\nAAAAAAAA...\n>hit1\nAAAAAA--...\n'} |
| search_templates| True| BOOLEAN | Whether to search for structural templates before prediction. | True |
| model_preset| True| ENUM ['monomer', 'monomer_ptm', 'monomer_casp14', 'multimer'] | AlphaFold model configuration to use. Monomer presets are supported; 'multimer' is not supported in this node. | monomer |
| models_to_relax| True| ENUM ['NONE', 'BEST', 'ALL'] | Controls post-relaxation. Relaxation is currently not supported and will raise an error unless set to 'NONE'. | NONE |
| enable_gpu_relax| True| BOOLEAN | If relaxation were enabled, this would select GPU vs CPU for relaxation. Currently unused (relaxation not supported). | True |
| skip_models| True| STRING | Comma-separated list of model indices (1–5) to skip during prediction. Cannot skip all models. | 2,4 |
| seed| True| INT | Base random seed. For multiple inputs, subsequent items increment the seed by index. | 42 |
| mode| True| ENUM ['MOCK', 'PROD', 'TEST'] | Execution mode. MOCK uses predefined outputs, PROD calls the service, TEST uses minimal settings for quick runs. | PROD |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| folding.pdb| PDB | Dictionary of ranked PDB structures keyed as '<sequence_id>_<ranked_model_name>' with PDB content as values. | {'seq1_rank_1': 'ATOM ...', 'seq1_rank_2': 'ATOM ...'} |

## Important Notes
- Relaxation is not supported. Set models_to_relax to 'NONE' or the node will raise an error.
- Multimer preset is not supported in this node. Selecting 'multimer' will raise an error.
- skip_models must contain indices in the range 1–5 and cannot include all five models.
- In TEST mode, the node overrides settings for speed: disables template search and skips all models except the first.
- Provide valid A3M content per sequence ID. The node converts A3M to Stockholm and extracts FASTA from A3M; IDs must remain consistent.
- MOCK mode returns precomputed results for quick demonstrations and debugging.

## Troubleshooting
- Error about skip_models range or skipping all models: Ensure indices are between 1 and 5 and that at least one model remains unskipped.
- NotImplementedError for relaxation: Set models_to_relax='NONE'. Relaxation is not available.
- NotImplementedError for multimer: Use a monomer preset ('monomer', 'monomer_ptm', or 'monomer_casp14').
- Mismatch between FASTA and feature IDs: Check your A3M inputs are well-formed and sequence IDs are consistent. Recreate A3M with the MSA Search node if needed.
- Slow or timeout: Reduce sequence length or complexity, skip more models (e.g., '2,3,4,5'), or use TEST mode for quick checks.
- Unexpected MOCK-like outputs: Verify 'mode' is set to 'PROD' when you intend to run live inference.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Protein Structure Prediction/AlphafoldNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

