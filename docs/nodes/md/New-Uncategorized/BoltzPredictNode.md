# Boltz Predict

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a Boltz protein design/prediction job using a prepared Boltz YAML configuration and its auxiliary files. It returns ranked structures and confidence metrics, and optionally binding affinity predictions if requested in the YAML. Supports tuning of diffusion/recycling/sampling parameters, output format, and MSA handling.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzPredictNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use after constructing inputs with Boltz nodes: build sequences, constraints, templates, and optional properties; combine them into a valid Boltz YAML and files using BoltzYAMLCombinerNode; then connect both outputs here. Configure sampling/recycling and other options as needed, set a seed, and run to obtain predicted structures and metrics. Include an affinity property (and at least one ligand sequence) in the YAML if you want affinity predictions.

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
<tr><td style="word-wrap: break-word;">boltz_yaml</td><td>True</td><td style="word-wrap: break-word;">BOLTZ_YAML</td><td style="word-wrap: break-word;">Boltz YAML configuration produced by BoltzYAMLCombinerNode. Must contain at least one sequence; include properties (e.g., affinity) if desired.</td><td style="word-wrap: break-word;">{'version': 1, 'sequences': [{'protein': {'id': 'A', 'sequence': 'ACDEFGHIKLM'}}], 'properties': [{'affinity': {'binder': 'L'}}]}</td></tr>
<tr><td style="word-wrap: break-word;">boltz_files</td><td>True</td><td style="word-wrap: break-word;">BOLTZ_FILES</td><td style="word-wrap: break-word;">Auxiliary files referenced by the YAML (e.g., MSA .a3m files, template PDBs) as a filename-to-content map.</td><td style="word-wrap: break-word;">{'msa_1.a3m': '>seqA\nACDEFGHIKLM', 'template_1.pdb': 'HEADER...'}</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed for reproducibility. For multiple sequences, an offset per sequence is applied internally.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">recycling_steps</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of recycling steps for refinement. Range 1–20.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">sampling_steps</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of diffusion sampling steps. Range 50–500.</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">How many independent diffusion samples to generate per sequence. Range 1–25.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">max_parallel_samples</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of samples evaluated in parallel.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">step_scale</td><td>False</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Diffusion step scale (temperature-like parameter). Range 1.0–2.0.</td><td style="word-wrap: break-word;">1.638</td></tr>
<tr><td style="word-wrap: break-word;">output_format</td><td>False</td><td style="word-wrap: break-word;">['pdb', 'mmcif']</td><td style="word-wrap: break-word;">Output structure file format.</td><td style="word-wrap: break-word;">pdb</td></tr>
<tr><td style="word-wrap: break-word;">num_workers</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Worker processes for multiprocessing. 0 disables multiprocessing. Range 0–8.</td><td style="word-wrap: break-word;">0</td></tr>
<tr><td style="word-wrap: break-word;">max_msa_seqs</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of MSA sequences to use. Range 256–16384.</td><td style="word-wrap: break-word;">8192</td></tr>
<tr><td style="word-wrap: break-word;">subsample_msa</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Whether to subsample MSA sequences.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">num_subsampled_msa</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">If subsampling, how many MSA sequences to keep. Range 256–4096.</td><td style="word-wrap: break-word;">1024</td></tr>
<tr><td style="word-wrap: break-word;">use_potentials</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Enable inference-time potentials (improves quality, may be slower).</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">write_full_pae</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Include full Predicted Aligned Error (PAE) matrices in outputs.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">write_full_pde</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Include full Predicted Distance Error (PDE) matrices in outputs.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">affinity_mw_correction</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Apply molecular weight correction for affinity scoring (only used if affinity is requested).</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">sampling_steps_affinity</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Sampling steps specifically for affinity estimation. Range 50–500.</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples_affinity</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of diffusion samples used for affinity estimation. Range 1–10.</td><td style="word-wrap: break-word;">5</td></tr>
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
<tr><td style="word-wrap: break-word;">structures.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of ranked predicted structures keyed by name (possibly prefixed by sequence names). Format depends on output_format (PDB or mmCIF content).</td><td style="word-wrap: break-word;">{'sequence_0_rank_001.pdb': 'MODEL 1\nATOM ...\nENDMDL'}</td></tr>
<tr><td style="word-wrap: break-word;">confidence.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Dictionary of confidence metrics per output (e.g., pLDDT/PAE), keyed by names matching structures.</td><td style="word-wrap: break-word;">{'sequence_0_confidence.json': '{"plddt": [...], "pae": [[...]]}'}</td></tr>
<tr><td style="word-wrap: break-word;">affinity.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Dictionary of affinity prediction results if requested in the YAML; will be empty if affinity was not requested.</td><td style="word-wrap: break-word;">{'sequence_0_affinity.json': '{"kd": 1.2, "unit": "uM"}'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Affinity predictions require both an affinity property in boltz_yaml.properties and at least one ligand sequence. If affinity is requested without a ligand, the node raises an error.
- Outputs may contain multiple entries per sequence/sample; keys are prefixed with sequence names derived from input YAML for clarity.
- The node always returns three outputs; the affinity output will be empty if affinity prediction is not requested.
- Set output_format to 'mmcif' to receive mmCIF content in the structures mapping.
- num_workers set to 0 disables multiprocessing; increase cautiously based on available resources.
- MSA-related parameters only apply if protein sequences reference non-empty MSA files via the YAML/files mapping.

## Troubleshooting
- Error: 'Boltz YAML must contain at least one sequence' – Ensure you connected a valid boltz_yaml from BoltzYAMLCombinerNode with sequences.
- Error: 'Affinity prediction requires at least one ligand sequence' – Add a ligand sequence and an affinity property to the YAML if you enabled affinity, or disable affinity.
- Got empty or fewer structures than expected – Increase diffusion_samples or sampling_steps; verify sequences and constraints are valid.
- Mismatch between YAML and files – Ensure every referenced MSA/template filename exists in boltz_files and contents are non-empty.
- Unexpected runtime or timeouts – Reduce diffusion_samples/max_parallel_samples, or lower sampling_steps; verify compute capacity and consider num_workers adjustments.
