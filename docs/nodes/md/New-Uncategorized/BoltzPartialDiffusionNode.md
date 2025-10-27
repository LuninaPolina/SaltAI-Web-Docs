# Boltz Partial Diffusion

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs Boltz partial diffusion using a provided reference structure to refine only part of the structure. Supports both single-chain (simple) and multi-chain (multimer) systems, optional chain fixing, and can optionally record diffusion trajectories. If affinity prediction is requested in the YAML properties, corresponding affinity outputs are returned.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzPartialDiffusionNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after assembling your Boltz YAML and auxiliary files (e.g., sequences, constraints, templates, properties) with Boltz builder/combiner nodes. Provide one or more reference structures (PDB content) to anchor the partial diffusion, set which chains (if any) should remain fixed, and choose the fraction of the diffusion to apply. Enable trajectory saving to analyze intermediate steps. Integrate the outputs (ranked structures, confidence, optional trajectories, and optional affinity) into downstream analysis or visualization steps.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| boltz_yaml| True| BOLTZ_YAML | Boltz YAML configuration assembled from Boltz* builder nodes (e.g., sequences, constraints, templates, properties). Must include at least one sequence. | {'version': 1, 'sequences': [{'protein': {'id': 'A', 'sequence': 'MVLSPADKT...'}}]} |
| boltz_files| True| BOLTZ_FILES | Auxiliary files referenced by the YAML (e.g., MSA files, template PDBs) as a filename-to-content map. | {'msa_1.a3m': '>seqA\nMVLSP...\n', 'template_1.pdb': 'ATOM ...'} |
| reference_structures| True| PDB | Reference structure(s) used to guide partial diffusion (PDB content). Keys are filenames or labels; values are PDB text. | {'ref_model.pdb': 'ATOM ...'} |
| seed| True| INT | Base random seed. Each sequence entry may offset this seed internally. | 42 |
| partial_diffusion_fraction| False| FLOAT | Fraction of the diffusion process to run. 0.0 means no diffusion; 1.0 means full diffusion. | 0.25 |
| save_trajectory| False| BOOLEAN | If true, saves diffusion trajectories for analysis. | True |
| fixed_chains| False| STRING | Comma-separated chain IDs to keep fixed (e.g., A,B). Must match chain IDs defined in the YAML. | A,B |
| recycling_steps| False| INT | Number of recycling steps used during inference. | 3 |
| sampling_steps| False| INT | Number of sampling steps during diffusion. | 200 |
| diffusion_samples| False| INT | Number of diffusion samples to generate. | 1 |
| max_parallel_samples| False| INT | Maximum number of samples processed in parallel. | 5 |
| step_scale| False| FLOAT | Diffusion step scale (temperature-like parameter). | 1.638 |
| output_format| False| pdb\|mmcif | Format for output structures. Options: pdb or mmcif. | pdb |
| num_workers| False| INT | Number of worker processes (0 disables multiprocessing). | 0 |
| use_potentials| False| BOOLEAN | Use inference-time potentials (recommended for partial diffusion). | True |
| write_full_pae| False| BOOLEAN | If true, writes full PAE matrix to confidence output. | False |
| write_full_pde| False| BOOLEAN | If true, writes full PDE matrix to confidence output. | False |
| max_msa_seqs| False| INT | Maximum number of MSA sequences to include. | 8192 |
| subsample_msa| False| BOOLEAN | If true, subsamples the MSA to the specified number. | False |
| num_subsampled_msa| False| INT | Number of subsampled MSA sequences when subsample_msa is enabled. | 1024 |
| affinity_mw_correction| False| BOOLEAN | Apply molecular weight correction for affinity prediction (used only if affinity property is requested). | False |
| sampling_steps_affinity| False| INT | Sampling steps used for affinity prediction (when requested). | 200 |
| diffusion_samples_affinity| False| INT | Number of diffusion samples for affinity prediction (when requested). | 5 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| structures.pdb| PDB | Ranked predicted structures as a mapping from name to PDB (or mmCIF) content. | {'sequence_0_ranked_0.pdb': 'ATOM ...'} |
| confidence.json| JSON | Confidence metrics (e.g., pLDDT/PAE) per structure as a JSON-like mapping. | {'sequence_0_confidence.json': '{"plddt": [...], "pae": [...]}'} |
| trajectory.pdb| PDB | Saved diffusion trajectory frames (if save_trajectory is true), as a mapping name to PDB content. | {'sequence_0_trajectory.pdb': 'MODEL 1 ... ENDMDL ...'} |
| affinity.json| JSON | Affinity prediction outputs (only if affinity property is requested in YAML). | {'sequence_0_affinity.json': '{"affinity": {...}}'} |

## Important Notes
- Reference structures are required and must be valid PDB content; at least one entry must be provided.
- Chain IDs used in fixed_chains must exist in the YAML sequences; otherwise validation will fail.
- partial_diffusion_fraction must be between 0.0 and 1.0; lower values keep the structure closer to the reference.
- Trajectory outputs are only meaningful if save_trajectory is enabled; otherwise trajectories may be empty or omitted.
- Affinity outputs are produced only if the YAML includes an affinity property; ensure your YAML includes the appropriate properties and relevant binder entities.
- Use of inference-time potentials (use_potentials) is enabled by default here because it generally improves partial diffusion stability.

## Troubleshooting
- Error: 'Boltz YAML must contain at least one sequence' — Ensure you connected a valid YAML from BoltzYAMLCombinerNode with sequences populated.
- Error: 'Reference structures are required...' — Provide at least one PDB reference in reference_structures as a dict of name->PDB content.
- Error: 'Fixed chains {...} not found in YAML sequences' — Verify the chain IDs you listed in fixed_chains exist in the YAML's sequence IDs.
- Empty or missing trajectories — Enable save_trajectory to record diffusion steps; if already enabled, verify that the run completed successfully.
- No affinity output — Confirm the YAML includes an affinity property and appropriate binder chain; otherwise affinity.json will be absent.
- Poor results or little change from reference — Increase partial_diffusion_fraction, adjust step_scale, or raise sampling_steps; consider enabling or tuning potentials.
