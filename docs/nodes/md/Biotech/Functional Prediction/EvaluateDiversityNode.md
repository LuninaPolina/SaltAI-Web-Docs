# Evaluate Diversity

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Clusters and scores a set of protein structures (PDBs) by structural diversity. It assigns each input structure to a cluster based on a TM-score threshold and returns a CSV summarizing the cluster indices per structure. Supports parallel processing and different run modes (MOCK/PROD/TEST).

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/EvaluateDiversityNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after generating or loading multiple candidate protein structures to quantify how diverse they are. Provide a collection of PDBs; the node will compare them pairwise, cluster them using the specified TM-score threshold, and return a CSV mapping each structure to a cluster index. Typical workflows: evaluating diversity of designs after folding; selecting representatives from diverse clusters.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">A collection of structures to evaluate. Provide one or more PDB entries (named items) to be clustered by structural similarity.</td><td style="word-wrap: break-word;">{'design_A_ranked_0': '<PDB content or path>', 'design_B_ranked_0': '<PDB content or path>', 'design_C_ranked_0': '<PDB content or path>'}</td></tr>
<tr><td style="word-wrap: break-word;">max_ctm_threshold</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Maximum TM-score threshold used to separate clusters. Lower values enforce stricter separation (more clusters); higher values allow more structures to group together.</td><td style="word-wrap: break-word;">0.6</td></tr>
<tr><td style="word-wrap: break-word;">num_processes</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of processes to use for parallel diversity evaluation. Increase to speed up large batches, subject to system limits.</td><td style="word-wrap: break-word;">8</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">ENUM[MOCK, PROD, TEST]</td><td style="word-wrap: break-word;">Execution mode. MOCK returns predefined demo results; PROD runs the actual evaluation service; TEST uses minimal parameters for quicker runs (limits to first structure and sets num_processes=1).</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table containing diversity clustering results for each input structure. Includes a cluster index assignment per PDB (and may include other scoring fields depending on the service).</td><td style="word-wrap: break-word;">name,cluster_index design_A_ranked_0,0 design_B_ranked_0,1 design_C_ranked_0,0</td></tr>
</tbody>
</table>
</div>

## Important Notes
- In TEST mode, only the first provided structure is processed and num_processes is set to 1 for speed.
- The TM-score threshold must be between 0.0 and 1.0; typical default is 0.6.
- Provide multiple PDBs to get meaningful clustering; with a single PDB, the output will reflect a single cluster.
- MOCK mode returns predefined CSV rows adapted to your input names; use for demonstrations or UI wiring.
- Runtime scales with the number of structures (pairwise comparisons). Adjust num_processes accordingly.
- Output is returned as a CSV string and labeled as score.csv.

## Troubleshooting
- Empty or trivial output: Ensure you provided at least one valid PDB entry and, for clustering insights, more than one structure.
- Timeouts or very long runs: Reduce the number of input structures, increase num_processes, or run in TEST mode to validate setup.
- Invalid threshold errors: Set max_ctm_threshold within [0.0, 1.0].
- Memory/CPU saturation: Lower num_processes or batch your PDBs into smaller groups.
- Unexpected MOCK-like results: Check mode is set to PROD to run the actual evaluation service.
- CSV missing rows for some structures: Verify each PDB input has a unique key/name and valid content.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/EvaluateDiversityNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

