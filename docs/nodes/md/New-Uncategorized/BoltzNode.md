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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a3m| True| A3M | MSA search results for one or more sequences as a dict {sequence_id: a3m_content}. Each value should be valid A3M text. | {"seq1": ">sequence1\nAAAA-...\n:...", "seq2": ">sequence2\nMKVL-..."} |
| recycling_steps| True| INT | Number of recycling iterations during prediction. Higher values may improve accuracy but increase runtime. | 10 |
| diffusion_samples| True| INT | How many structure samples to generate via diffusion for each input. More samples provide greater diversity at increased cost. | 5 |
| seed| True| INT | Base random seed. For batched inputs, each subsequent sequence uses seed + index to ensure variation. | 42 |
| mode| True| ["MOCK", "PROD", "TEST"] | Execution mode: PROD runs the full service, TEST uses minimal parameters for quick checks, MOCK returns predefined data for demos. | PROD |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| folding.pdb| PDB | Ranked predicted structures as a dict {composite_id: pdb_content}. Keys typically combine the input sequence ID with the model/rank. | {"seq1_rank_1": "ATOM ...\nEND", "seq1_rank_2": "ATOM ..."} |
| confidence_scores.json| JSON | Confidence metrics per predicted structure (e.g., pLDDT, PAE) as a dict keyed similarly to the PDB outputs. | {"seq1_rank_1": {"plddt": 0.85, "pae": [[...],[...]]}} |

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
