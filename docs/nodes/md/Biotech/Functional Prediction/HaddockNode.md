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
<tr><td style="word-wrap: break-word;">candidate_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of candidate protein structures to be docked. Keys are model names; values are PDB strings.</td><td style="word-wrap: break-word;">{'cand_1': 'ATOM ... END', 'cand_2': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">target_pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary containing exactly one target protein structure to dock against. The node will error if more than one target is provided.</td><td style="word-wrap: break-word;">{'target': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">docking_inputs_config</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">HADDOCK configuration parameters in TOML-like format controlling stages (topoaa, rigidbody, flexref, emref, clustfcc, caprieval, etc.). In TEST mode the node overrides to minimal sampling.</td><td style="word-wrap: break-word;">run_dir = "" ncores = 56 mode = "local" [topoaa] autohis = true [rigidbody] sampling = 100 ambig_fname = "" tolerance = 20 [caprieval] ...</td></tr>
<tr><td style="word-wrap: break-word;">target_specs</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated residue numbers on the target protein defining interface residues. Leave empty for unconstrained docking.</td><td style="word-wrap: break-word;">10,11,45,46,90</td></tr>
<tr><td style="word-wrap: break-word;">candidate_specs</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated residue numbers on the candidate protein defining interface residues. Leave empty for unconstrained docking.</td><td style="word-wrap: break-word;">5,6,25,26,27</td></tr>
<tr><td style="word-wrap: break-word;">candidate_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated chain IDs to consider in the candidate structure. Leave empty to use all.</td><td style="word-wrap: break-word;">A,B</td></tr>
<tr><td style="word-wrap: break-word;">target_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated chain IDs to consider in the target structure. Leave empty to use all.</td><td style="word-wrap: break-word;">A</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">['MOCK','PROD','TEST']</td><td style="word-wrap: break-word;">Execution mode. MOCK uses predefined results, PROD runs the docking service, TEST uses minimal sampling for speed.</td><td style="word-wrap: break-word;">PROD</td></tr>
<tr><td style="word-wrap: break-word;">timeout</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum time (seconds) to wait for each docking job response.</td><td style="word-wrap: break-word;">4000</td></tr>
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
<tr><td style="word-wrap: break-word;">best.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary mapping each candidate name to its best-scoring docked model PDB.</td><td style="word-wrap: break-word;">{'cand_1': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">bound.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of all generated bound complex models for each candidate (keys include candidate and model identifiers).</td><td style="word-wrap: break-word;">{'cand_1_model_1': 'ATOM ... END', 'cand_1_model_2': 'ATOM ... END'}</td></tr>
<tr><td style="word-wrap: break-word;">scores.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">Combined CAPRI evaluation table for all produced models across candidates. Includes per-model metrics keyed with candidate prefixes.</td><td style="word-wrap: break-word;">model,cand,irmsd,lrmsd,f_nat,...\nmodel_1,cand_1,1.5,2.0,0.55,...</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/HaddockNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

