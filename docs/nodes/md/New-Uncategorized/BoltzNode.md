# Boltz (DEPRECATED - Use Boltz-2)

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs Boltz-based protein structure prediction from MSA inputs (A3M) and returns ranked PDB structures with confidence metrics. Supports batching multiple sequences via a dict input and configurable parameters for recycling and diffusion sampling. This node is deprecated; use Boltz2StructurePredictionNode for improved features and long-term support.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have MSA (A3M) results for one or more protein sequences and need Boltz-style structure predictions. Provide an A3M dict keyed by sequence IDs; the node generates multiple structure samples per sequence, ranks them, and returns PDBs alongside confidence scores. Prefer Boltz2StructurePredictionNode for new workflows; this node is for legacy pipelines that still expect Boltz behavior.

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
<tr><td style="word-wrap: break-word;">a3m</td><td>True</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">MSA search results for one or more sequences as a dict {sequence_id: a3m_content}. Each value should be valid A3M text.</td><td style="word-wrap: break-word;">{"seq1": ">sequence1\nAAAA-...\n:...", "seq2": ">sequence2\nMKVL-..."}</td></tr>
<tr><td style="word-wrap: break-word;">recycling_steps</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of recycling iterations during prediction. Higher values may improve accuracy but increase runtime.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">diffusion_samples</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">How many structure samples to generate via diffusion for each input. More samples provide greater diversity at increased cost.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed. For batched inputs, each subsequent sequence uses seed + index to ensure variation.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">["MOCK", "PROD", "TEST"]</td><td style="word-wrap: break-word;">Execution mode: PROD runs the full service, TEST uses minimal parameters for quick checks, MOCK returns predefined data for demos.</td><td style="word-wrap: break-word;">PROD</td></tr>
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
<tr><td style="word-wrap: break-word;">folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Ranked predicted structures as a dict {composite_id: pdb_content}. Keys typically combine the input sequence ID with the model/rank.</td><td style="word-wrap: break-word;">{"seq1_rank_1": "ATOM ...\nEND", "seq1_rank_2": "ATOM ..."}</td></tr>
<tr><td style="word-wrap: break-word;">confidence_scores.json</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Confidence metrics per predicted structure (e.g., pLDDT, PAE) as a dict keyed similarly to the PDB outputs.</td><td style="word-wrap: break-word;">{"seq1_rank_1": {"plddt": 0.85, "pae": [[...],[...]]}}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Note: This node is deprecated. Use Boltz2StructurePredictionNode (input_format="fasta") for enhanced features such as YAML input, ligands, DNA/RNA, potentials, and affinity prediction.
- Note: Input must be A3M content per sequence in a dict. If you start from FASTA, run an MSA search first to produce A3M.
- Note: In TEST mode, parameters are minimized (e.g., recycling_steps=1, diffusion_samples=1) to reduce runtime and cost, which may lower accuracy.
- Note: For multiple sequences, seeds are automatically incremented (seed + index) to diversify results.
- Note: Increasing recycling_steps and diffusion_samples improves coverage/diversity but may significantly increase runtime.
- Note: Output keys combine the input sequence identifier with a rank/model identifier; keep input IDs clean and unique to avoid confusion.

## Troubleshooting
- Issue: Empty or invalid A3M input. Ensure each dict value is valid A3M text and that keys are unique per sequence.
- Issue: No or few structures returned. Try increasing diffusion_samples or check that the A3M contains sufficient depth/quality.
- Issue: Poor confidence scores. Increase recycling_steps, improve MSA quality, or consider migrating to Boltz-2 for better performance.
- Issue: Long runtimes. Reduce diffusion_samples and/or recycling_steps, use TEST mode for quick validation, or process fewer sequences at once.
- Issue: Confusing output keys. Use clear, unique sequence IDs in the input A3M dict so the composite output keys are easy to interpret.
