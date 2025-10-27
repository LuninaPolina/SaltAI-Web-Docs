# RF Diffusion Symmetry Config

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Prepares a symmetry configuration dictionary for RF Diffusion protein design runs. It validates and normalizes the requested symmetry (cyclic, dihedral, or polyhedral) and bundles additional symmetry-related controls like recentring, radius, neighbor modeling, and symmetric self-conditioning.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/RFDiffusionSymmetryConfigNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to define symmetry constraints before running RF Diffusion. Connect its output to the RF Diffusion node to enforce the specified symmetry during sampling. Typical workflow: provide a valid symmetry string (e.g., c2, d5, tetrahedral), adjust radius and behavior flags, then feed the resulting config into RF Diffusion.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| symmetry| True| STRING | Type of symmetry to sample. Supports cyclic (cn, e.g., c2), dihedral (dn, e.g., d5), or one of tetrahedral/octahedral/icosahedral. Leave empty for no symmetry. | c2 |
| recenter| True| BOOLEAN | If true, repositions the complex so its center aligns with the origin. | True |
| radius| True| INT | Distance from the symmetry center to the placement of symmetric subunits. Must be >= 1. | 10 |
| model_only_neighbors| True| BOOLEAN | If true, model only neighboring subunits of the asymmetric unit instead of the full symmetric assembly. | False |
| symmetric_self_cond| True| BOOLEAN | If true, enforces symmetry during intermediate steps of the diffusion process. | True |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| symmetry_config| JSON | Configuration dictionary to pass into the RF Diffusion node, including validated symmetry and related flags. | {'symmetry': 'c2', 'recenter': True, 'radius': 10, 'model_only_neighbors': False, 'symmetric_self_cond': True} |

## Important Notes
- Symmetry string is validated: accepted formats are cn/dn (e.g., c2, d5) or tetrahedral/octahedral/icosahedral. An empty string is treated as no symmetry.
- The symmetry value is normalized to lowercase; invalid values raise an error.
- All inputs are presented as required by the node, but they have defaults for convenience.
- Radius must be a positive integer (>= 1).
- Output is intended to be connected directly to the RF Diffusion node's symmetry configuration input.

## Troubleshooting
- Invalid symmetry string: Ensure it matches cn/dn (e.g., c3, d7) or one of tetrahedral/octahedral/icosahedral, or leave empty for no symmetry.
- Unexpected no-symmetry behavior: If you want symmetry, do not leave the field empty; provide a valid symmetry value.
- Geometry issues (clashes or unrealistic placements): Increase the radius value or adjust model_only_neighbors.
- No effect seen in RF Diffusion: Confirm the symmetry_config output is connected to the correct input on the RF Diffusion node.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionSymmetryConfigNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

