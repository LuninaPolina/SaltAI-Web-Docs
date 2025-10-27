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
<tr><td style="word-wrap: break-word;">a3m</td><td>True</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Dictionary mapping sequence IDs to A3M-formatted MSA content for each sequence to fold.</td><td style="word-wrap: break-word;">{'seq1': '>query\nAAAAAAAA...\n>hit1\nAAAAAA--...\n'}</td></tr>
<tr><td style="word-wrap: break-word;">search_templates</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Whether to search for structural templates before prediction.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">model_preset</td><td>True</td><td style="word-wrap: break-word;">ENUM ['monomer', 'monomer_ptm', 'monomer_casp14', 'multimer']</td><td style="word-wrap: break-word;">AlphaFold model configuration to use. Monomer presets are supported; 'multimer' is not supported in this node.</td><td style="word-wrap: break-word;">monomer</td></tr>
<tr><td style="word-wrap: break-word;">models_to_relax</td><td>True</td><td style="word-wrap: break-word;">ENUM ['NONE', 'BEST', 'ALL']</td><td style="word-wrap: break-word;">Controls post-relaxation. Relaxation is currently not supported and will raise an error unless set to 'NONE'.</td><td style="word-wrap: break-word;">NONE</td></tr>
<tr><td style="word-wrap: break-word;">enable_gpu_relax</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If relaxation were enabled, this would select GPU vs CPU for relaxation. Currently unused (relaxation not supported).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">skip_models</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of model indices (1–5) to skip during prediction. Cannot skip all models.</td><td style="word-wrap: break-word;">2,4</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed. For multiple inputs, subsequent items increment the seed by index.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">ENUM ['MOCK', 'PROD', 'TEST']</td><td style="word-wrap: break-word;">Execution mode. MOCK uses predefined outputs, PROD calls the service, TEST uses minimal settings for quick runs.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of ranked PDB structures keyed as '<sequence_id>_<ranked_model_name>' with PDB content as values.</td><td style="word-wrap: break-word;">{'seq1_rank_1': 'ATOM ...', 'seq1_rank_2': 'ATOM ...'}</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Structure Prediction/AlphafoldNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

