# RF Diffusion Contigmap Config

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds a JSON configuration for RF Diffusion that specifies contigmap-related masking and length constraints. It parses user-friendly range strings into a structured config covering sequence/structure inpainting, provided (unmasked) sequence regions, and target sequence length. Designed to be passed directly into the RF Diffusion node.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/RFDiffusionContigmapConfigNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when preparing an RF Diffusion run and you need to define which sequence positions to mask (inpaint), which to keep (provide), and optional structure-masking indices, along with overall sequence length constraints. Connect its output (contigmap_config) to the corresponding input on the RF Diffusion node. Leave fields empty if you do not want to constrain that aspect.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| inpaint_seq| True| STRING | Sequence regions to mask (to be redesigned) in the same inclusive-range format used for contigs. Supports single or multiple ranges, optionally with chain identifiers. | A100-120,B45-60 |
| inpaint_str| True| STRING | Structure indices to mask (3D coordinates to be inpainted). Uses inclusive ranges, often with chain IDs, matching RF Diffusion conventions. | B165-178 |
| provide_seq| True| STRING | Sequence regions to keep (unmask). Use inclusive ranges; multiple ranges can be comma-separated. | 172-177,200-205 |
| length| True| STRING | Target sequence length or an inclusive length range. This must be numeric (no chain IDs). | 100-150 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| contigmap_config| JSON | Contigmap configuration object suitable for the RF Diffusion node. Contains parsed values for inpaint_seq, inpaint_str, provide_seq, and length (unset fields will be null/empty). | {'inpaint_seq': 'A100-120', 'inpaint_str': 'B165-178', 'provide_seq': '172-177,200-205', 'length': '100-150'} |

## Important Notes
- Input strings use inclusive ranges; multiple ranges are typically comma-separated.
- inpaint_seq and inpaint_str accept contig-like formats (e.g., optional chain letters + numeric ranges).
- length must be numeric (e.g., 100 or 100-150); chain identifiers are not allowed.
- Leaving any field empty results in that aspect being unconstrained in the generated config.
- This node only builds configuration; it does not run RF Diffusion. Connect its output to the RF Diffusion node.

## Troubleshooting
- Invalid range format: Ensure ranges are inclusive and correctly formatted (e.g., 100-120 or A5-15; separate multiples with commas).
- Chain IDs in length: Remove any chain letters from the length field; it must be numeric only.
- Unexpected behavior when fields are empty: Empty inputs are treated as no constraint; provide explicit ranges if you expect masking or length limits.
- Downstream node rejects config: Verify the output is connected to the RF Diffusion node's contigmap_config input and that other RF Diffusion inputs (e.g., contigs) are also valid.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionContigmapConfigNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

