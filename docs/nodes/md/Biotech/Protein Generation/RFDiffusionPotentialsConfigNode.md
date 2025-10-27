# RF Diffusion Potentials Config

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds a configuration object describing guiding potentials for RF Diffusion-based protein design. It parses a semicolon-separated string of potential specifications, sets global scaling/decay behavior, and configures oligomer contact behavior and optional substrate targeting. Empty fields are normalized to null where appropriate.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/RFDiffusionPotentialsConfigNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to define and tune guiding potentials before running RF Diffusion. Provide one or more potentials in the specified format, set the global guide scale and decay schedule, and optionally define oligomer-wide contact rules, custom inter-chain contacts, or a ligand substrate. Connect its output to the 'potentials_config' input of an RF Diffusion node alongside other config nodes (e.g., symmetry, contigmap, denoiser).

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
<tr><td style="word-wrap: break-word;">guiding_potentials</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Semicolon-separated list of potentials, each as comma-separated key:value pairs beginning with type:potential_type. Supported examples include: monomer_ROG, binder_ROG, dimer_ROG, binder_ncontacts, interface_ncontacts, monomer_contacts, olig_contacts, substrate_contacts. If left empty, no guiding potentials are applied.</td><td style="word-wrap: break-word;">type:monomer_ROG,weight:1,min_dist:15;type:olig_contacts,weight_intra:1,weight_inter:0.5,r_0:8,d_0:2</td></tr>
<tr><td style="word-wrap: break-word;">guide_scale</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Global scale factor applied to the guiding potentials.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">guide_decay</td><td>True</td><td style="word-wrap: break-word;">['constant', 'linear', 'quadratic', 'cubic']</td><td style="word-wrap: break-word;">Decay schedule controlling how the guide strength changes over diffusion steps.</td><td style="word-wrap: break-word;">constant</td></tr>
<tr><td style="word-wrap: break-word;">olig_inter_all</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, applies inter-chain contact potential to all off-diagonal chain pairs (global inter-chain contacts).</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">olig_intra_all</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, applies intra-chain contact potential to all diagonal (within-chain) positions (global intra-chain contacts).</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">olig_custom_contact</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated custom contacts between chain pairs. Use '!' for repulsive and '&' for attractive interactions between chains. Empty string means no custom contacts.</td><td style="word-wrap: break-word;">A!B,B&C</td></tr>
<tr><td style="word-wrap: break-word;">substrate</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Ligand residue name in the input PDB to target for substrate-based potentials (HETATM). Empty string disables substrate targeting.</td><td style="word-wrap: break-word;">ATP</td></tr>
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
<tr><td style="word-wrap: break-word;">potentials_config</td><td style="word-wrap: break-word;">JSON</td><td style="word-wrap: break-word;">Configuration object containing parsed potentials and global settings for RF Diffusion.</td><td style="word-wrap: break-word;">{"guiding_potentials": ["type:monomer_ROG,weight:1,min_dist:15", "type:olig_contacts,weight_intra:1,weight_inter:0.5"], "guide_scale": 10, "guide_decay": "constant", "olig_inter_all": false, "olig_intra_all": false, "olig_custom_contact": "A!B,B&C", "substrate": "ATP"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Guiding potentials must be provided as a semicolon-separated list; each potential is comma-separated key:value pairs starting with type:...
- If guiding_potentials is empty or only whitespace, it is set to null and no guiding potentials are applied.
- olig_custom_contact is set to null when left empty; use chain IDs found in your design (e.g., A, B, C).
- substrate is trimmed; if empty it becomes null. When using substrate_contacts, ensure the residue exists as a ligand (HETATM) in the input PDB (e.g., LLK, HEM, ATP).
- This node does not validate potential types or argument correctness beyond basic parsing; downstream nodes may error on invalid specifications.

## Troubleshooting
- Malformed guiding_potentials string: Ensure potentials are separated by ';' and key:value pairs by ',' with no missing keys (e.g., type:monomer_ROG,weight:1).
- Unexpected downstream errors about potentials: Verify potential type names and argument names/values match supported options for your RF Diffusion setup.
- No effect from guiding potentials: Check that guiding_potentials is not empty and that guide_scale is greater than 0; also confirm the decay schedule is appropriate.
- Substrate-based potentials not working: Confirm the substrate residue name matches a ligand in your PDB (HETATM) and spelling/case are correct.
- Custom oligomer contacts ignored: Verify chain IDs (e.g., A, B) exist in your model and the syntax uses '!' for repulsive and '&' for attractive (e.g., A!B,B&C).

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionPotentialsConfigNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

