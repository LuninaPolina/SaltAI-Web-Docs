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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| chain_id| True| STRING | Primary chain identifier to assign the ligand to. | L |
| ligand_type| True| CHOICE ['smiles', 'ccd'] | How the ligand is specified: 'smiles' for a SMILES string or 'ccd' for a PDB chemical component ID. | smiles |
| ligand_smiles| False| STRING | SMILES string of the ligand. Required when ligand_type is 'smiles'. | CC(=O)Oc1ccccc1C(=O)O |
| ligand_ccd| False| STRING | PDB CCD (Chemical Component Dictionary) 3-letter code. Required when ligand_type is 'ccd'. | HEM |
| multiple_chains| False| STRING | Comma-separated additional chain IDs for identical copies of the same ligand. | M,N |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| ligand_sequence| * | A list containing one ligand entry formatted for Boltz YAML consumption. The structure includes the ligand id (single chain ID or list of IDs) and either 'smiles' or 'ccd' depending on the chosen type. | [{"ligand": {"id": ["L","M"], "smiles": "CCO"}}] |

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
