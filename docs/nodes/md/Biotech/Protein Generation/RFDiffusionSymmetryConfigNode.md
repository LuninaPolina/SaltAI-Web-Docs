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
<tr><td style="word-wrap: break-word;">symmetry</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Type of symmetry to sample. Supports cyclic (cn, e.g., c2), dihedral (dn, e.g., d5), or one of tetrahedral/octahedral/icosahedral. Leave empty for no symmetry.</td><td style="word-wrap: break-word;">c2</td></tr>
<tr><td style="word-wrap: break-word;">recenter</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, repositions the complex so its center aligns with the origin.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">radius</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Distance from the symmetry center to the placement of symmetric subunits. Must be >= 1.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">model_only_neighbors</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, model only neighboring subunits of the asymmetric unit instead of the full symmetric assembly.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">symmetric_self_cond</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, enforces symmetry during intermediate steps of the diffusion process.</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">symmetry_config</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Configuration dictionary to pass into the RF Diffusion node, including validated symmetry and related flags.</td><td style="word-wrap: break-word;">{'symmetry': 'c2', 'recenter': True, 'radius': 10, 'model_only_neighbors': False, 'symmetric_self_cond': True}</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionSymmetryConfigNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

