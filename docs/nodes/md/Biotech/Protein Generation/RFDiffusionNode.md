# RF Diffusion

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Generates protein backbone designs using RFdiffusion with support for unconditional generation, motif scaffolding, partial diffusion, symmetry, denoising, and guiding potentials. It accepts an optional input PDB for conditional or partial-diffusion tasks and can output trajectories from the reverse diffusion process. The node aggregates multiple configuration sub-nodes (symmetry, contigmap, denoiser, potentials) into a single inference request.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/RFDiffusionNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to design protein backbones with RFdiffusion. For unconditional sampling, provide only a length range via contigs and leave input_pdb empty. For motif scaffolding, supply an input PDB and contigs describing fixed motifs and flexible regions. For partial diffusion (to preserve some structure while redesigning), provide input_pdb, set partial_T < 50, and ensure contigs match the full layout and residue counts of the input structure. Optionally plug in outputs of RF Diffusion Symmetry/Contigmap/Denoiser/Potentials Config nodes for advanced control.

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
<tr><td style="word-wrap: break-word;">checkpoint</td><td>True</td><td style="word-wrap: break-word;">['Auto','Base','Complex_base','Complex_Fold_base','InpaintSeq','InpaintSeq_Fold','ActiveSite','Base_epoch8','Complex_beta']</td><td style="word-wrap: break-word;">Checkpoint to use. Auto chooses based on inputs; manual selection should match task type.</td><td style="word-wrap: break-word;">Auto</td></tr>
<tr><td style="word-wrap: break-word;">write_trajectory</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, include trajectory outputs from the reverse diffusion process.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">model_runner</td><td>True</td><td style="word-wrap: break-word;">['default','SelfConditioning','ScaffoldedSampler']</td><td style="word-wrap: break-word;">Sampler variant to use for RFdiffusion inference.</td><td style="word-wrap: break-word;">SelfConditioning</td></tr>
<tr><td style="word-wrap: break-word;">align_motif</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Align the model’s predicted motif to the provided input motif (for motif scaffolding).</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">final_step</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Reverse diffusion stopping step (1–50). Higher values speed up inference by stopping earlier (may affect quality).</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">contigs</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Sequence layout. Unconditional: specify only a length range (e.g., 100-100). Conditional: combine fixed motifs (A10-25), flexible gaps (5-15), and chain breaks (/0). For partial diffusion, must fully match input PDB residue counts and chain order.</td><td style="word-wrap: break-word;">5-15/A10-25/30-40/0 B1-100</td></tr>
<tr><td style="word-wrap: break-word;">hotspot_res</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated target residues for interaction design in conditional/ppi tasks (chain+index). Leave empty for unconditional.</td><td style="word-wrap: break-word;">A30,A33,A34</td></tr>
<tr><td style="word-wrap: break-word;">partial_T</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Start timestep for denoising (0–49). Use 50 to disable (full diffusion). Values <50 enable partial diffusion and require an input PDB and a full contigs layout.</td><td style="word-wrap: break-word;">50</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base randomness seed; also used to derive deterministic design numbering.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">['MOCK','PROD','TEST']</td><td style="word-wrap: break-word;">Execution mode. MOCK returns static results; PROD runs the service; TEST reduces compute for faster turnaround.</td><td style="word-wrap: break-word;">PROD</td></tr>
<tr><td style="word-wrap: break-word;">input_pdb</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Input structure for conditional (motif scaffolding) or partial diffusion. Omit for unconditional generation.</td><td style="word-wrap: break-word;">{pdb_id: 'input', file_path: '/path/to/input.pdb'}</td></tr>
<tr><td style="word-wrap: break-word;">symmetry_config</td><td>False</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Additional symmetry configuration (from RF Diffusion Symmetry Config node).</td><td style="word-wrap: break-word;">{"symmetry":"c3","recenter":true,"radius":10,"model_only_neighbors":false,"symmetric_self_cond":true}</td></tr>
<tr><td style="word-wrap: break-word;">contigmap_config</td><td>False</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Additional contig mapping options (from RF Diffusion Contigmap Config node). In unconditional mode, only 'length' may be set; others must be empty.</td><td style="word-wrap: break-word;">{"inpaint_seq":null,"inpaint_str":null,"provide_seq":null,"length":"100-100"}</td></tr>
<tr><td style="word-wrap: break-word;">denoiser_config</td><td>False</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Denoiser configuration (from RF Diffusion Denoiser Config node).</td><td style="word-wrap: break-word;">{"noise_scale_ca":1.0,"final_noise_scale_ca":1.0,"ca_noise_schedule_type":"constant","noise_scale_frame":1.0,"final_noise_scale_frame":1.0,"frame_noise_schedule_type":"constant"}</td></tr>
<tr><td style="word-wrap: break-word;">potentials_config</td><td>False</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Guiding potentials configuration (from RF Diffusion Potentials Config node).</td><td style="word-wrap: break-word;">{"guiding_potentials":["type:monomer_ROG,weight:1,min_dist:15"],"guide_scale":10,"guide_decay":"constant","olig_inter_all":false,"olig_intra_all":false,"olig_custom_contact":null,"substrate":null}</td></tr>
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
<tr><td style="word-wrap: break-word;">generation.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Primary generated backbone designs. May contain multiple designs with deterministic per-design seeds.</td><td style="word-wrap: break-word;">{pdb_id: 'generation_0', file_path: '/path/to/rf_diffusion/generation_0.pdb'}</td></tr>
<tr><td style="word-wrap: break-word;">trajectory_Xt-1.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Trajectory of Xt-1 structures across steps if write_trajectory is true; otherwise may be empty or omitted by the service.</td><td style="word-wrap: break-word;">{pdb_id: 'trajectory_Xt-1_0', file_path: '/path/to/rf_diffusion/trajectory_Xt-1_0.pdb'}</td></tr>
<tr><td style="word-wrap: break-word;">trajectory_pX0.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Trajectory of pX0 predictions across steps if write_trajectory is true; otherwise may be empty or omitted by the service.</td><td style="word-wrap: break-word;">{pdb_id: 'trajectory_pX0_0', file_path: '/path/to/rf_diffusion/trajectory_pX0_0.pdb'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Contigs is required. Unconditional mode must use only a numeric length range (e.g., 100-100) with no chain letters.
- Conditional mode requires an input PDB. For full diffusion (partial_T=50), contigs must include at least one fixed motif region (e.g., A10-25).
- Partial diffusion (partial_T<50) requires an input PDB and a full contigs layout exactly matching the residue counts and chain order of the input structure.
- In unconditional mode, hotspot_res must be empty and contigmap_config fields other than length must be empty.
- Seed controls deterministic design numbering; the node derives per-design seeds automatically.
- Setting write_trajectory=false will disable trajectory outputs to speed up runs.
- Mode TEST reduces compute by increasing final_step and disabling some options for faster feedback; use PROD for real results.

## Troubleshooting
- Error: Non empty `contigs` must be passed. Fix: Provide a valid contigs string (e.g., '100-100' for unconditional or motif/flex layout for conditional).
- Error: For unconditional sampling, expected `contigs` to specify only length range... Fix: Remove chain letters and motif syntax; use numeric length only (e.g., '120-120').
- Error: For unconditional sampling, expected `hotspot_res` to be empty... Fix: Clear hotspot_res or switch to conditional mode with an input PDB.
- Error: For partial diffusion sampling, expected `input_pdb` to be provided. Fix: Provide an input PDB and ensure partial_T<50.
- Error: For conditional sampling, expected contigs to specify at least one fixed region... Fix: Include a motif block like 'A10-25' in contigs when partial_T=50.
- Unexpected empty trajectory outputs. Fix: Ensure write_trajectory=true and avoid TEST mode, which may disable trajectory writing.
- Layout mismatch in partial diffusion. Fix: Ensure contigs fully matches the residue counts and chain order of the provided input PDB (e.g., per-chain lengths and chain breaks).

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

