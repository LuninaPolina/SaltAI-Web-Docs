# Boltz Multimer

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs Boltz multimeric protein structure prediction for a binder-target complex using paired MSAs for each chain. Generates ranked PDB models and accompanying confidence metrics. This node is deprecated; prefer Boltz2MultimerNode for enhanced features and long-term support.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzMultimerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use when you have multiple binder sequences (each with an MSA) to dock against a single target (with its own MSA) and want multimeric structure predictions. Provide a single target A3M and one or more binder A3Ms; optionally specify target interface residues to bias contacts. The node returns ranked complex structures and per-model confidence scores.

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
<tr><td style="word-wrap: break-word;">binder_a3m</td><td>True</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">MSA(s) for the binder chain(s). Accepts a dictionary of A3M contents keyed by binder IDs; each entry represents one binder to evaluate against the same target.</td><td style="word-wrap: break-word;">{'binder_1': '>binder_1\nACDEFG...\n>sequence2\nACD---...\n', 'binder_2': '>binder_2\nMKTLLV...\n'}</td></tr>
<tr><td style="word-wrap: break-word;">target_a3m</td><td>True</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">MSA for the target chain. Must contain exactly one entry (a single target).</td><td style="word-wrap: break-word;">{'target': '>target\nMSEQNNTEMTFQIQRIYTKDIS...\n'}</td></tr>
<tr><td style="word-wrap: break-word;">recycling_steps</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of recycling iterations to refine predictions. Higher values can improve accuracy at additional compute cost.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of structural samples to generate per input, enabling diversity in predictions.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">target_specs</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated residue indices on the target chain that define the binding interface (used as contact constraints). Leave empty to disable.</td><td style="word-wrap: break-word;">12,13,45,46,100</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed. If multiple binders are provided, each binder uses an incremented seed (seed + index).</td><td style="word-wrap: break-word;">42</td></tr>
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
<tr><td style="word-wrap: break-word;">folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Ranked predicted complex structures. Returned as a dict mapping composite IDs to PDB contents (e.g., binderID_rank_X).</td><td style="word-wrap: break-word;">{'binder_1_rank_1': 'ATOM      1  N  ...', 'binder_1_rank_2': 'ATOM      1  N  ...'}</td></tr>
<tr><td style="word-wrap: break-word;">confidence_scores.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Per-model confidence metrics for the predictions, keyed to match the PDB outputs.</td><td style="word-wrap: break-word;">{'binder_1_rank_1': {'pLDDT_mean': 82.1, 'ipTM': 0.78, 'PAE_summary': {'median': 7.5}}, 'binder_1_rank_2': {'pLDDT_mean': 75.4, 'ipTM': 0.71}}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node is deprecated. Migrate to Boltz2MultimerNode for improved functionality and support.
- Only one target A3M is supported. Supplying more than one target entry will cause an error.
- If multiple binders are provided, each binder is paired with the same single target and processed independently.
- target_specs is optional; when provided, it should be residue indices for the target chain only.
- Output keys combine the binder ID and model rank (e.g., binderID_rank_1), which you can use to track results per binder.
- Seeds increment per binder (seed + i), enabling reproducibility across batches.

## Troubleshooting
- Error: "Boltz doesn't support multiple target A3Ms! Please pass a single target." Ensure target_a3m contains exactly one sequence/MSA entry.
- No or poor binding interface: If results do not reflect intended interface, provide target_specs as contact residues to bias docking.
- Inconsistent identifiers: Use clear, unique keys for binder_a3m entries to make output mapping easier (binder IDs will appear in output keys).
- Long runtimes or timeouts: Reduce diffusion_samples and/or recycling_steps for faster turnaround; consider running fewer binders at a time.
