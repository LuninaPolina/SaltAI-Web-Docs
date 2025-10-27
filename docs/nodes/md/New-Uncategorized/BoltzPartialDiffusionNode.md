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
<tr><td style="word-wrap: break-word;">boltz_yaml</td><td>True</td><td style="word-wrap: break-word;">BOLTZ_YAML</td><td style="word-wrap: break-word;">Boltz YAML configuration assembled from Boltz* builder nodes (e.g., sequences, constraints, templates, properties). Must include at least one sequence.</td><td style="word-wrap: break-word;">{'version': 1, 'sequences': [{'protein': {'id': 'A', 'sequence': 'MVLSPADKT...'}}]}</td></tr>
<tr><td style="word-wrap: break-word;">boltz_files</td><td>True</td><td style="word-wrap: break-word;">BOLTZ_FILES</td><td style="word-wrap: break-word;">Auxiliary files referenced by the YAML (e.g., MSA files, template PDBs) as a filename-to-content map.</td><td style="word-wrap: break-word;">{'msa_1.a3m': '>seqA\nMVLSP...\n', 'template_1.pdb': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">reference_structures</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Reference structure(s) used to guide partial diffusion (PDB content). Keys are filenames or labels; values are PDB text.</td><td style="word-wrap: break-word;">{'ref_model.pdb': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed. Each sequence entry may offset this seed internally.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">partial_diffusion_fraction</td><td>False</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Fraction of the diffusion process to run. 0.0 means no diffusion; 1.0 means full diffusion.</td><td style="word-wrap: break-word;">0.25</td></tr>
<tr><td style="word-wrap: break-word;">save_trajectory</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, saves diffusion trajectories for analysis.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">fixed_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated chain IDs to keep fixed (e.g., A,B). Must match chain IDs defined in the YAML.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">recycling_steps</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of recycling steps used during inference.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">sampling_steps</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of sampling steps during diffusion.</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of diffusion samples to generate.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">max_parallel_samples</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of samples processed in parallel.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">step_scale</td><td>False</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Diffusion step scale (temperature-like parameter).</td><td style="word-wrap: break-word;">1.638</td></tr>
<tr><td style="word-wrap: break-word;">output_format</td><td>False</td><td style="word-wrap: break-word;">pdb\|mmcif</td><td style="word-wrap: break-word;">Format for output structures. Options: pdb or mmcif.</td><td style="word-wrap: break-word;">pdb</td></tr>
<tr><td style="word-wrap: break-word;">num_workers</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of worker processes (0 disables multiprocessing).</td><td style="word-wrap: break-word;">0</td></tr>
<tr><td style="word-wrap: break-word;">use_potentials</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Use inference-time potentials (recommended for partial diffusion).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">write_full_pae</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, writes full PAE matrix to confidence output.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">write_full_pde</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, writes full PDE matrix to confidence output.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">max_msa_seqs</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of MSA sequences to include.</td><td style="word-wrap: break-word;">8192</td></tr>
<tr><td style="word-wrap: break-word;">subsample_msa</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, subsamples the MSA to the specified number.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">num_subsampled_msa</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of subsampled MSA sequences when subsample_msa is enabled.</td><td style="word-wrap: break-word;">1024</td></tr>
<tr><td style="word-wrap: break-word;">affinity_mw_correction</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Apply molecular weight correction for affinity prediction (used only if affinity property is requested).</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">sampling_steps_affinity</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Sampling steps used for affinity prediction (when requested).</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples_affinity</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of diffusion samples for affinity prediction (when requested).</td><td style="word-wrap: break-word;">5</td></tr>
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
<tr><td style="word-wrap: break-word;">structures.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Ranked predicted structures as a mapping from name to PDB (or mmCIF) content.</td><td style="word-wrap: break-word;">{'sequence_0_ranked_0.pdb': 'ATOM ...'}</td></tr>
<tr><td style="word-wrap: break-word;">confidence.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Confidence metrics (e.g., pLDDT/PAE) per structure as a JSON-like mapping.</td><td style="word-wrap: break-word;">{'sequence_0_confidence.json': '{"plddt": [...], "pae": [...]}'}</td></tr>
<tr><td style="word-wrap: break-word;">trajectory.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Saved diffusion trajectory frames (if save_trajectory is true), as a mapping name to PDB content.</td><td style="word-wrap: break-word;">{'sequence_0_trajectory.pdb': 'MODEL 1 ... ENDMDL ...'}</td></tr>
<tr><td style="word-wrap: break-word;">affinity.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Affinity prediction outputs (only if affinity property is requested in YAML).</td><td style="word-wrap: break-word;">{'sequence_0_affinity.json': '{"affinity": {...}}'}</td></tr>
</tbody>
</table>
</div>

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
