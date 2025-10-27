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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| steps| True| INT | Number of SDE integration steps. | 500 |
| chain_length| True| INT | Target protein chain length for generation. | 100 |
| tspan| True| STRING | Comma-separated time span for SDE integration. Parsed as a list of floats. | 1.0, 0.001 |
| langevin_factor| True| FLOAT | Strength of the Langevin noise during integration. | 2.0 |
| langevin_isothermal| True| BOOLEAN | Use isothermal variant of the Langevin SDE. | false |
| inverse_temperature| True| FLOAT | Inverse temperature parameter used in the SDE. | 10.0 |
| initialize_noise| True| BOOLEAN | Whether to initialize noise at the start of integration. | true |
| integrate_func| True| CHOICE | Numerical integrator for the SDE. | euler_maruyama |
| sde_func| True| CHOICE | Select the SDE/ODE formulation. | reverse_sde |
| trajectory_length| True| INT | Number of sampled steps to include in trajectory outputs (must be <= steps). | 200 |
| full_output| True| BOOLEAN | Return full outputs (protein sample trajectory, Xhat, and Xunc). If false, only the final generation is returned. | false |
| swap_chain_names| True| STRING | Optional comma-separated pair of chain names to swap post-generation. | A,B |
| order_chain_names| True| STRING | Optional comma-separated pair of chain names specifying desired chain order. | A,B |
| seed| True| INT | Base seed for deterministic generation. Per-output seeds are derived from this. | 42 |
| mode| True| CHOICE | Execution mode. MOCK uses predefined data, PROD calls the service, TEST runs a reduced, fast configuration. | PROD |
| input_pdb| False| PDB | Optional initial PDB for conditional generation. If provided, the process will condition on this structure. | PDB file or reference |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| generation.pdb| PDB | Final generated protein structure. | PDB file representing the generated structure |
| trajectory.pdb| PDB | Sample trajectory over integration steps (returned when full_output is true). | PDB file with multiple MODEL records over steps |
| Xhat_trajectory.pdb| PDB | Xhat trajectory (model’s denoised estimate across steps; returned when full_output is true). | PDB file with trajectory frames |
| Xunc_trajectory.pdb| PDB | Xunc trajectory (unconditioned estimate across steps; returned when full_output is true). | PDB file with trajectory frames |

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

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Protein Generation/ChromaNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

