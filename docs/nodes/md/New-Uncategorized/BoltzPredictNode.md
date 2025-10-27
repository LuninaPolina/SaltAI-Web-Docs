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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| boltz_yaml| True| BOLTZ_YAML | Boltz YAML configuration produced by BoltzYAMLCombinerNode. Must contain at least one sequence; include properties (e.g., affinity) if desired. | {'version': 1, 'sequences': [{'protein': {'id': 'A', 'sequence': 'ACDEFGHIKLM'}}], 'properties': [{'affinity': {'binder': 'L'}}]} |
| boltz_files| True| BOLTZ_FILES | Auxiliary files referenced by the YAML (e.g., MSA .a3m files, template PDBs) as a filename-to-content map. | {'msa_1.a3m': '>seqA\nACDEFGHIKLM', 'template_1.pdb': 'HEADER...'} |
| seed| True| INT | Base random seed for reproducibility. For multiple sequences, an offset per sequence is applied internally. | 42 |
| recycling_steps| False| INT | Number of recycling steps for refinement. Range 1–20. | 3 |
| sampling_steps| False| INT | Number of diffusion sampling steps. Range 50–500. | 200 |
| diffusion_samples| False| INT | How many independent diffusion samples to generate per sequence. Range 1–25. | 1 |
| max_parallel_samples| False| INT | Maximum number of samples evaluated in parallel. | 5 |
| step_scale| False| FLOAT | Diffusion step scale (temperature-like parameter). Range 1.0–2.0. | 1.638 |
| output_format| False| ['pdb', 'mmcif'] | Output structure file format. | pdb |
| num_workers| False| INT | Worker processes for multiprocessing. 0 disables multiprocessing. Range 0–8. | 0 |
| max_msa_seqs| False| INT | Maximum number of MSA sequences to use. Range 256–16384. | 8192 |
| subsample_msa| False| BOOLEAN | Whether to subsample MSA sequences. | False |
| num_subsampled_msa| False| INT | If subsampling, how many MSA sequences to keep. Range 256–4096. | 1024 |
| use_potentials| False| BOOLEAN | Enable inference-time potentials (improves quality, may be slower). | False |
| write_full_pae| False| BOOLEAN | Include full Predicted Aligned Error (PAE) matrices in outputs. | False |
| write_full_pde| False| BOOLEAN | Include full Predicted Distance Error (PDE) matrices in outputs. | False |
| affinity_mw_correction| False| BOOLEAN | Apply molecular weight correction for affinity scoring (only used if affinity is requested). | False |
| sampling_steps_affinity| False| INT | Sampling steps specifically for affinity estimation. Range 50–500. | 200 |
| diffusion_samples_affinity| False| INT | Number of diffusion samples used for affinity estimation. Range 1–10. | 5 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| structures.pdb| PDB | Dictionary of ranked predicted structures keyed by name (possibly prefixed by sequence names). Format depends on output_format (PDB or mmCIF content). | {'sequence_0_rank_001.pdb': 'MODEL 1\nATOM ...\nENDMDL'} |
| confidence.json| JSON | Dictionary of confidence metrics per output (e.g., pLDDT/PAE), keyed by names matching structures. | {'sequence_0_confidence.json': '{"plddt": [...], "pae": [[...]]}'} |
| affinity.json| JSON | Dictionary of affinity prediction results if requested in the YAML; will be empty if affinity was not requested. | {'sequence_0_affinity.json': '{"kd": 1.2, "unit": "uM"}'} |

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
