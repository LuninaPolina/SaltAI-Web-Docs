# Haddock

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs HADDOCK docking between a candidate protein and a single target protein. It supports configurable docking parameters (TOML), optional residue interface specifications for both proteins, and chain selection. Returns the best model per candidate, all bound models, and a combined CAPRI evaluation score table.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/HaddockNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to dock one or more candidate structures against a single target structure. Provide optional interface residue lists and chain selections to constrain docking. Choose mode: PROD for real runs, TEST for very fast minimal sampling, or MOCK for predefined demo results. Integrate after structure generation/folding and before binding-affinity analysis.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| candidate_pdb| True| PDB | Dictionary of candidate protein structures to be docked. Keys are model names; values are PDB strings. | {'cand_1': 'ATOM ... END', 'cand_2': 'ATOM ... END'} |
| target_pdb| True| PDB | Dictionary containing exactly one target protein structure to dock against. The node will error if more than one target is provided. | {'target': 'ATOM ... END'} |
| docking_inputs_config| True| STRING | HADDOCK configuration parameters in TOML-like format controlling stages (topoaa, rigidbody, flexref, emref, clustfcc, caprieval, etc.). In TEST mode the node overrides to minimal sampling. | run_dir = ""
ncores = 56
mode = "local"
[topoaa]
autohis = true
[rigidbody]
sampling = 100
ambig_fname = ""
tolerance = 20
[caprieval]
... |
| target_specs| False| STRING | Comma-separated residue numbers on the target protein defining interface residues. Leave empty for unconstrained docking. | 10,11,45,46,90 |
| candidate_specs| False| STRING | Comma-separated residue numbers on the candidate protein defining interface residues. Leave empty for unconstrained docking. | 5,6,25,26,27 |
| candidate_chains| False| STRING | Comma-separated chain IDs to consider in the candidate structure. Leave empty to use all. | A,B |
| target_chains| False| STRING | Comma-separated chain IDs to consider in the target structure. Leave empty to use all. | A |
| mode| True| ['MOCK','PROD','TEST'] | Execution mode. MOCK uses predefined results, PROD runs the docking service, TEST uses minimal sampling for speed. | PROD |
| timeout| True| INT | Maximum time (seconds) to wait for each docking job response. | 4000 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| best.pdb| PDB | Dictionary mapping each candidate name to its best-scoring docked model PDB. | {'cand_1': 'ATOM ... END'} |
| bound.pdb| PDB | Dictionary of all generated bound complex models for each candidate (keys include candidate and model identifiers). | {'cand_1_model_1': 'ATOM ... END', 'cand_1_model_2': 'ATOM ... END'} |
| scores.csv| CSV | Combined CAPRI evaluation table for all produced models across candidates. Includes per-model metrics keyed with candidate prefixes. | model,cand,irmsd,lrmsd,f_nat,...\nmodel_1,cand_1,1.5,2.0,0.55,... |

## Important Notes
- This node requires exactly one target structure; multiple targets will raise an error.
- In TEST mode, sampling is reduced (e.g., rigidbody sampling = 1) to speed up runs and results will be minimal/illustrative.
- Interface residues and chain filters are optional; leave empty for unconstrained docking.
- MOCK mode returns fixed demo data from bundled mock files and should not be used for real evaluation.
- Timeout applies to the underlying docking job; for large sampling increase timeout accordingly.
- The score CSV aggregates per-candidate results and prefixes rows by candidate name for easy comparison.

## Troubleshooting
- Error: 'Haddock doesn't support multiple target proteins' — Ensure target_pdb contains exactly one entry.
- No or empty outputs — Check that candidate_pdb and target_pdb PDB strings are valid and chains/residue specifications refer to existing residues/chains.
- Invalid list inputs — target_specs/candidate_specs should be comma-separated integers; chains should be comma-separated chain IDs without spaces or with proper splitting.
- Runs take too long — Lower sampling in docking_inputs_config or use TEST mode to validate the pipeline, then restore higher sampling.
- Scores.csv missing rows — If docking produced few/no models (due to constraints), relax residue specs or chain restrictions.
- Timeouts — Increase the timeout input or reduce workload (sampling/models).

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Functional Prediction/HaddockNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

