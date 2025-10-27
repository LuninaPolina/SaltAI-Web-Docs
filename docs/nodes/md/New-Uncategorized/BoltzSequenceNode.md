# Boltz Sequence Builder

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Constructs a single molecular sequence entry (protein, DNA, RNA, or ligand) formatted for Boltz YAML workflows. Supports direct string or FASTA input for polymers, optional MSA for proteins, chemical specification for ligands, chain duplication, residue modifications, and cyclic polymers. Output is a list containing one sequence spec, ready to be combined with other Boltz YAML components.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzSequenceNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to define one chain or ligand for a Boltz design/prediction job. For proteins/DNA/RNA, provide the sequence (as plain text or FASTA); for proteins you can also attach MSA (A3M or text). For ligands, specify either a SMILES or a CCD code. If you need identical copies of the same entity, list additional chain IDs. Feed the resulting list to Boltz YAML combiner or directly into higher-level Boltz nodes that assemble full YAML configurations.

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
<tr><td style="word-wrap: break-word;">entity_type</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Type of molecular entity to build. Controls which inputs are required and how the sequence is interpreted.</td><td style="word-wrap: break-word;">protein</td></tr>
<tr><td style="word-wrap: break-word;">chain_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Primary chain identifier for this entity in the complex.</td><td style="word-wrap: break-word;">A</td></tr>
<tr><td style="word-wrap: break-word;">sequence</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Polymer sequence for protein/DNA/RNA. Accepts plain sequence or FASTA text. If FASTA is provided here, header name is used as sequence name.</td><td style="word-wrap: break-word;">MKTAYIAKQRQISFVKSHFSRQ... (protein) or >seq1\nMKTAYI... (FASTA)</td></tr>
<tr><td style="word-wrap: break-word;">sequence_fasta</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Polymer sequence provided via FASTA input type (alternative to 'sequence'). The FASTA header (up to first whitespace) is used as the sequence name.</td><td style="word-wrap: break-word;">{'my_protein': '>my_protein\\nMKTAYIAKQR...'}</td></tr>
<tr><td style="word-wrap: break-word;">msa_content</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Protein MSA content as raw string (A3M-style text). If omitted and no msa_a3m is provided, an 'empty' MSA is used.</td><td style="word-wrap: break-word;">>seq1\nMKTAYI...\n>seq2\nMK-AYI...</td></tr>
<tr><td style="word-wrap: break-word;">msa_a3m</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Protein MSA provided as A3M input type (alternative to 'msa_content').</td><td style="word-wrap: break-word;">{'my_msa.a3m': '>seq1\\nMKTAYI...'}</td></tr>
<tr><td style="word-wrap: break-word;">ligand_smiles</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Ligand specification by SMILES (used when entity_type is 'ligand'). Provide either this OR 'ligand_ccd', not both.</td><td style="word-wrap: break-word;">CC(=O)Oc1ccccc1C(=O)O</td></tr>
<tr><td style="word-wrap: break-word;">ligand_ccd</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Ligand specification by PDB CCD three-letter code (used when entity_type is 'ligand'). Provide either this OR 'ligand_smiles', not both.</td><td style="word-wrap: break-word;">ATP</td></tr>
<tr><td style="word-wrap: break-word;">modifications</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Residue-level modifications for polymers, one per line in 'position:ccd_code' format. Applied to protein/DNA/RNA.</td><td style="word-wrap: break-word;">5:SEP\n10:MSE</td></tr>
<tr><td style="word-wrap: break-word;">cyclic</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Marks the polymer as cyclic.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">multiple_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of additional chain IDs to create identical copies of the same entity.</td><td style="word-wrap: break-word;">B,C</td></tr>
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
<tr><td style="word-wrap: break-word;">sequences</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list with a single sequence specification dict in Boltz YAML-compatible structure. Contains entity type key (protein/dna/rna/ligand), id (single chain ID or list), and fields like sequence, _sequence_name, msa, modifications, cyclic, or ligand attributes.</td><td style="word-wrap: break-word;">[{'protein': {'id': ['A', 'B'], 'sequence': 'MKTAYIAKQR...', '_sequence_name': 'my_protein', 'msa': 'empty', 'modifications': [{'position': 5, 'ccd': 'SEP'}], 'cyclic': True}}]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For protein/dna/rna: a sequence is required via 'sequence' or 'sequence_fasta'; otherwise the node raises an error.
- Protein FASTA headers are used to set an internal _sequence_name; plain sequences default to a generic name like protein_sequence.
- Protein MSA: if neither 'msa_a3m' nor 'msa_content' is provided, the node sets msa to 'empty'.
- Ligand input requires exactly one of 'ligand_smiles' or 'ligand_ccd'; providing both raises an error.
- multiple_chains duplicates the same entity across listed chain IDs; the 'id' becomes a list when more than one chain is specified.
- Modifications must be one per line in 'position:ccd_code' format; invalid lines are ignored with a warning and not included.
- cyclic applies only to polymers (protein/dna/rna).

## Troubleshooting
- Error: 'Sequence is required for protein/dna/rna' — Provide the polymer sequence via 'sequence' or 'sequence_fasta'.
- Error: 'Provide either SMILES or CCD code, not both' — For ligands, fill only one of 'ligand_smiles' or 'ligand_ccd'.
- Protein sequence parsed but becomes empty — If you pasted FASTA, ensure sequence lines are present under the header; header-only FASTA is invalid.
- Invalid modification format warnings — Ensure each line follows 'position:ccd_code' (e.g., '10:MSE').
- MSA not being used — When providing 'msa_content', ensure it is non-empty text; for 'msa_a3m', provide a valid A3M input mapping with at least one entry.
- Unexpected chain IDs — Check 'multiple_chains' format (e.g., 'B,C') with commas only; spaces are trimmed.
