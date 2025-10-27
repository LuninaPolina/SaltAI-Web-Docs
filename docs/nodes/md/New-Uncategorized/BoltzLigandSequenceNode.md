# Boltz Ligand Sequence

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a ligand specification in Boltz YAML-ready format. Supports defining ligands either by SMILES string or by PDB CCD code, and can assign the ligand to one or multiple chain IDs. Produces a data structure suitable for combining with other Boltz sequence/configuration nodes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzLigandSequenceNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to include a small-molecule ligand in a Boltz modeling job. Choose the input mode: SMILES for custom molecules, or CCD for known PDB components. If the same ligand should appear on multiple identical chains, list the additional chain IDs. Feed the output into a Boltz combiner (e.g., Boltz YAML Combiner) alongside protein sequences and constraints before running prediction.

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
<tr><td style="word-wrap: break-word;">chain_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Primary chain identifier to assign the ligand to.</td><td style="word-wrap: break-word;">L</td></tr>
<tr><td style="word-wrap: break-word;">ligand_type</td><td>True</td><td style="word-wrap: break-word;">CHOICE ['smiles', 'ccd']</td><td style="word-wrap: break-word;">How the ligand is specified: 'smiles' for a SMILES string or 'ccd' for a PDB chemical component ID.</td><td style="word-wrap: break-word;">smiles</td></tr>
<tr><td style="word-wrap: break-word;">ligand_smiles</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">SMILES string of the ligand. Required when ligand_type is 'smiles'.</td><td style="word-wrap: break-word;">CC(=O)Oc1ccccc1C(=O)O</td></tr>
<tr><td style="word-wrap: break-word;">ligand_ccd</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">PDB CCD (Chemical Component Dictionary) 3-letter code. Required when ligand_type is 'ccd'.</td><td style="word-wrap: break-word;">HEM</td></tr>
<tr><td style="word-wrap: break-word;">multiple_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated additional chain IDs for identical copies of the same ligand.</td><td style="word-wrap: break-word;">M,N</td></tr>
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
<tr><td style="word-wrap: break-word;">ligand_sequence</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list containing one ligand entry formatted for Boltz YAML consumption. The structure includes the ligand id (single chain ID or list of IDs) and either 'smiles' or 'ccd' depending on the chosen type.</td><td style="word-wrap: break-word;">[{"ligand": {"id": ["L","M"], "smiles": "CCO"}}]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Ligand type determines required input**: Provide 'ligand_smiles' when ligand_type is 'smiles', or 'ligand_ccd' when ligand_type is 'ccd'.
- **Multiple chains**: Use 'multiple_chains' to duplicate the same ligand across several chains (identical copies).
- **Whitespace is trimmed**: Inputs like chain IDs and ligand strings are stripped of surrounding whitespace.
- **Output is aggregator-ready**: The output is intended to be combined with other Boltz nodes (e.g., sequences, constraints) before prediction.
- **Strict validation**: The node raises an error if the required field for the selected ligand_type is empty or if an invalid ligand_type is provided.

## Troubleshooting
- **Error: SMILES string is required when ligand_type is 'smiles'**: Ensure 'ligand_smiles' is provided and non-empty.
- **Error: CCD code is required when ligand_type is 'ccd'**: Provide a valid 3-letter CCD code in 'ligand_ccd'.
- **Invalid ligand type**: Set 'ligand_type' to either 'smiles' or 'ccd' only.
- **Ligand not duplicated across chains**: Verify 'multiple_chains' uses comma-separated IDs with no spaces (or ensure spaces are acceptable as they are trimmed) and that the IDs are correct.
- **Downstream combiner issues**: If another Boltz node cannot read the output, ensure you passed the entire 'ligand_sequence' output and combined it with compatible sequence/constraint structures.
