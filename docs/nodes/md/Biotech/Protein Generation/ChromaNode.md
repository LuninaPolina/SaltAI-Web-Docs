# Chroma

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

ChromaNode performs protein structure generation via stochastic differential equation (SDE) sampling. It can run unconditionally or conditionally (using an input PDB), supports different SDE/integration variants, and can optionally return full sampling trajectories. It also provides convenience options for chain name reordering and deterministic seeding.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/ChromaNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to generate protein structures from scratch (unconditional) or conditioned on an initial structure (conditional). Configure SDE parameters such as steps, time span, integration method, and temperature. For quicker tests, use TEST mode; for real runs, use PROD. Enable full_output to retrieve trajectories for analysis. Optionally provide an input PDB to start from and use swap/order chain tools to adjust chain naming.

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
<tr><td style="word-wrap: break-word;">steps</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of SDE integration steps.</td><td style="word-wrap: break-word;">500</td></tr>
<tr><td style="word-wrap: break-word;">chain_length</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Target protein chain length for generation.</td><td style="word-wrap: break-word;">100</td></tr>
<tr><td style="word-wrap: break-word;">tspan</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated time span for SDE integration. Parsed as a list of floats.</td><td style="word-wrap: break-word;">1.0, 0.001</td></tr>
<tr><td style="word-wrap: break-word;">langevin_factor</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Strength of the Langevin noise during integration.</td><td style="word-wrap: break-word;">2.0</td></tr>
<tr><td style="word-wrap: break-word;">langevin_isothermal</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Use isothermal variant of the Langevin SDE.</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">inverse_temperature</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Inverse temperature parameter used in the SDE.</td><td style="word-wrap: break-word;">10.0</td></tr>
<tr><td style="word-wrap: break-word;">initialize_noise</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Whether to initialize noise at the start of integration.</td><td style="word-wrap: break-word;">true</td></tr>
<tr><td style="word-wrap: break-word;">integrate_func</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Numerical integrator for the SDE.</td><td style="word-wrap: break-word;">euler_maruyama</td></tr>
<tr><td style="word-wrap: break-word;">sde_func</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Select the SDE/ODE formulation.</td><td style="word-wrap: break-word;">reverse_sde</td></tr>
<tr><td style="word-wrap: break-word;">trajectory_length</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of sampled steps to include in trajectory outputs (must be <= steps).</td><td style="word-wrap: break-word;">200</td></tr>
<tr><td style="word-wrap: break-word;">full_output</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Return full outputs (protein sample trajectory, Xhat, and Xunc). If false, only the final generation is returned.</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">swap_chain_names</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional comma-separated pair of chain names to swap post-generation.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">order_chain_names</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional comma-separated pair of chain names specifying desired chain order.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base seed for deterministic generation. Per-output seeds are derived from this.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Execution mode. MOCK uses predefined data, PROD calls the service, TEST runs a reduced, fast configuration.</td><td style="word-wrap: break-word;">PROD</td></tr>
<tr><td style="word-wrap: break-word;">input_pdb</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Optional initial PDB for conditional generation. If provided, the process will condition on this structure.</td><td style="word-wrap: break-word;">PDB file or reference</td></tr>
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
<tr><td style="word-wrap: break-word;">generation.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Final generated protein structure.</td><td style="word-wrap: break-word;">PDB file representing the generated structure</td></tr>
<tr><td style="word-wrap: break-word;">trajectory.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Sample trajectory over integration steps (returned when full_output is true).</td><td style="word-wrap: break-word;">PDB file with multiple MODEL records over steps</td></tr>
<tr><td style="word-wrap: break-word;">Xhat_trajectory.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Xhat trajectory (model’s denoised estimate across steps; returned when full_output is true).</td><td style="word-wrap: break-word;">PDB file with trajectory frames</td></tr>
<tr><td style="word-wrap: break-word;">Xunc_trajectory.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Xunc trajectory (unconditioned estimate across steps; returned when full_output is true).</td><td style="word-wrap: break-word;">PDB file with trajectory frames</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Trajectory outputs are only meaningful when full_output is true; otherwise they may be omitted or empty.
- trajectory_length must not exceed steps.
- tspan must be a comma-separated list of floats (e.g., start,end).
- swap_chain_names and order_chain_names expect exactly two chain IDs (e.g., A,B).
- In TEST mode, the node automatically reduces steps and trajectory_length to 100 and disables full_output for faster runs.
- Providing input_pdb switches the node to conditional generation and uses a longer timeout.
- Seeding is deterministic per output: derived from the base seed.

## Troubleshooting
- Invalid tspan format: Ensure tspan is a comma-separated pair of floats (e.g., 1.0, 0.001).
- Trajectory missing: Enable full_output and ensure trajectory_length <= steps.
- Chain rename issues: Provide exactly two chain IDs for swap_chain_names/order_chain_names, comma-separated with no spaces.
- Runs take too long: Use TEST mode or reduce steps/trajectory_length.
- Conditional generation not applied: Make sure input_pdb is connected and valid.
- Non-deterministic outputs: Set a fixed seed and keep other parameters unchanged between runs.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Generation/ChromaNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

