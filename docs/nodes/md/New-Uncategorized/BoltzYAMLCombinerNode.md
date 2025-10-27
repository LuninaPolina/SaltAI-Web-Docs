# Boltz YAML Combiner

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Combines sequences, constraints, templates, and properties into a single Boltz YAML configuration and a companion file bundle. It validates structure, enforces unique chain IDs across all entities, and converts inline MSA/template contents into external file references required by Boltz.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzYAMLCombinerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after assembling lists of sequences (and optionally constraints, templates, and properties) with Boltz builder nodes and Boltz List Combiner. Connect the resulting lists here to produce a finalized Boltz YAML dict plus an auxiliary files map. Feed both outputs into Boltz Predict or Boltz Partial Diffusion nodes.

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
<tr><td style="word-wrap: break-word;">sequences</td><td>True</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">List of sequence objects for proteins/DNA/RNA/ligands. Each item should include an id (chain ID or list of IDs) and required fields (e.g., sequence for biomolecules; smiles or ccd for ligands). Typically the combined output from BoltzListCombinerNode.</td><td style="word-wrap: break-word;">Output of BoltzListCombinerNode containing multiple BoltzSequenceNode/BoltzProteinSequenceNode/BoltzLigandSequenceNode items</td></tr>
<tr><td style="word-wrap: break-word;">constraints</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Optional list of constraint objects (e.g., bond, pocket, contact) built with BoltzConstraintNode and combined via BoltzListCombinerNode.</td><td style="word-wrap: break-word;">Output list from BoltzListCombinerNode containing BoltzConstraintNode items</td></tr>
<tr><td style="word-wrap: break-word;">templates</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Optional list of template objects built with BoltzTemplateNode and combined via BoltzListCombinerNode. Inline PDB/CIF contents will be converted to file references.</td><td style="word-wrap: break-word;">Output list from BoltzListCombinerNode containing BoltzTemplateNode items</td></tr>
<tr><td style="word-wrap: break-word;">properties</td><td>False</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">Optional list of property objects (e.g., affinity) built with BoltzPropertyNode and combined via BoltzListCombinerNode.</td><td style="word-wrap: break-word;">Output list from BoltzListCombinerNode containing BoltzPropertyNode items</td></tr>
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
<tr><td style="word-wrap: break-word;">boltz_yaml</td><td style="word-wrap: break-word;">BOLTZ_YAML</td><td style="word-wrap: break-word;">Validated Boltz YAML configuration as a dictionary, including version, sequences, and optional constraints/templates/properties. MSA/template fields reference filenames generated in boltz_files.</td><td style="word-wrap: break-word;">A dict containing keys like version, sequences, constraints, templates, properties</td></tr>
<tr><td style="word-wrap: break-word;">boltz_files</td><td style="word-wrap: break-word;">BOLTZ_FILES</td><td style="word-wrap: break-word;">Dictionary mapping generated filenames to file contents (e.g., msa_1.a3m, template_1.pdb). These are the auxiliary files referenced by boltz_yaml.</td><td style="word-wrap: break-word;">A dict mapping filenames to content strings for MSAs and template structures</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Unique chain IDs: All chain IDs across all sequences must be unique, including across multichain entries.
- Automatic versioning: If not provided, version is set to 1 in the YAML.
- Required fields: protein/dna/rna require a sequence; ligand requires exactly one of smiles or ccd (not both).
- MSA handling: Inline MSA contents are saved to unique .a3m files and replaced with filename references. Identical protein sequences will share the same MSA file automatically.
- Template handling: Inline PDB/CIF content in templates is saved to files (template_N.pdb/.cif) and replaced with filename references.
- Flexible inputs: The node accepts either single items or lists for sequences/constraints/templates/properties; single items are internally wrapped into lists.
- Output pairing: Always pass both boltz_yaml and boltz_files together to downstream Boltz nodes.

## Troubleshooting
- Duplicate chain ID found: Ensure every chain ID across all sequences is unique; rename duplicates.
- Missing required field in sequence: For proteins/DNA/RNA, include sequence; for ligands, include exactly one of smiles or ccd.
- Ligand has both smiles and ccd: Provide only one of these fields for any ligand entry.
- No sequences provided: Provide at least one sequence object (use BoltzSequenceNode or related builders and combine with BoltzListCombinerNode).
- Invalid entity type: Only protein, dna, rna, or ligand entries are permitted in sequences.
- MSA not referenced: If providing inline MSA content, connect it via the appropriate sequence builder. The node will create .a3m files and replace content with filenames.
- Template content empty: Ensure template structures contain valid PDB/CIF content before combining.
