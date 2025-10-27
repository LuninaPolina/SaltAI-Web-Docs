# Boltz Property Builder

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates property specifications for Boltz YAML configurations. Currently supports affinity prediction by specifying which chain acts as the binder (typically a ligand chain). Outputs a property list that can be merged with sequences, constraints, and templates to request property predictions during Boltz runs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzPropertyNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want Boltz to compute binding affinity. Provide the binder chain ID (e.g., the ligand chain) and leave property_type as 'affinity'. Connect its output to a BoltzListCombinerNode (if combining multiple items) and then into BoltzYAMLCombinerNode under the 'properties' input before running BoltzPredictNode or BoltzPartialDiffusionNode.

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
<tr><td style="word-wrap: break-word;">property_type</td><td>True</td><td style="word-wrap: break-word;">['affinity']</td><td style="word-wrap: break-word;">Select the property to include. Only 'affinity' is supported.</td><td style="word-wrap: break-word;">affinity</td></tr>
<tr><td style="word-wrap: break-word;">binder_chain</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Chain ID of the binder (typically the ligand chain) used for affinity prediction.</td><td style="word-wrap: break-word;">L</td></tr>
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
<tr><td style="word-wrap: break-word;">properties</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list of property objects ready to be included in a Boltz YAML (e.g., for affinity: [{"affinity": {"binder": "L"}}]). Connect to BoltzYAMLCombinerNode under 'properties'.</td><td style="word-wrap: break-word;">[{"affinity": {"binder": "L"}}]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Only the 'affinity' property type is supported.
- Binder chain ID is required and must correspond to a chain present in the sequences, typically a ligand chain.
- Affinity prediction requires at least one ligand sequence in the YAML; BoltzPredictNode will error if properties include affinity without a ligand.
- The node outputs a list of one property; use BoltzListCombinerNode to aggregate multiple properties if needed.
- Use BoltzYAMLCombinerNode to assemble the final Boltz YAML from sequences, constraints, templates, and properties.

## Troubleshooting
- Error: 'Binder chain ID is required' – Provide a non-empty binder_chain value (e.g., 'L').
- Error: 'Unsupported property type' – Only 'affinity' is valid; do not change property_type.
- Error in BoltzPredictNode: 'Affinity prediction requires at least one ligand sequence' – Ensure your sequences include a ligand (e.g., from BoltzLigandSequenceNode) and the binder_chain matches its chain ID.
- Affinity results missing – Confirm properties were connected to BoltzYAMLCombinerNode and the final boltz_yaml contains a 'properties' list with an affinity entry.
