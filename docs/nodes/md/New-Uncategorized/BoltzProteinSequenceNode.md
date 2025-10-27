# Boltz Protein Sequence

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds a protein sequence entry for Boltz YAML workflows. Accepts a protein sequence (FASTA), optional MSA (A3M), and optional chemical modifications or cyclic flag. Supports assigning one or multiple chain IDs and extracts a sequence name from the FASTA header for downstream identification.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/BoltzProteinSequenceNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to prepare a protein sequence payload for Boltz-based structure prediction or design. Connect it early in your workflow to define the protein chain(s), provide the sequence (FASTA), and optionally provide an MSA (A3M), residue modifications, or cyclic status. The output plugs into nodes that combine sequences, templates, constraints, and eventually submit to Boltz prediction.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| chain_id| True| STRING | Primary chain identifier for the protein. If multiple copies are needed, add more in multiple_chains. | A |
| sequence| True| FASTA | Protein sequence in FASTA format. If a header is present, the node extracts a sequence name for metadata. | >my_protein MKTAYIAKQRQISFVKSHFSRQ... |
| msa| False| A3M | Multiple sequence alignment in A3M format. If omitted or empty, the node sets MSA to 'empty'. | >seq1/1-200 MKTAYI---KQRQ... >seq2/1-200 MK-AYIAKQ-RQ... |
| modifications| False| STRING | Residue-level modifications, one per line, using 'position:ccd_code'. | 12:CYX 57:SEP |
| cyclic| False| BOOLEAN | Marks the protein as cyclic when true. | false |
| multiple_chains| False| STRING | Additional chain IDs for identical copies of the same protein, comma-separated. | B,C |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| protein_sequence| * | A list containing a single Boltz sequence object for a protein, including chain id(s), sequence, optional MSA, modifications, cyclic flag, and extracted sequence name metadata. | [{"protein": {"id": ["A","B"], "sequence": "MKTAYI...", "msa": "empty", "modifications": [{"position": 12, "ccd": "CYX"}], "_sequence_name": "my_protein", "cyclic": false}}] |

## Important Notes
- If MSA is not provided or is empty, the node sets msa to 'empty' automatically.
- If the FASTA has a header, the first header token is used as the sequence name and stored for downstream usage.
- Multiple identical chains can be specified via multiple_chains; the output id will be a single string for one chain or a list for multiple chains.
- Modifications must follow 'position:ccd_code' per line; invalid lines are ignored.
- The output format is designed for Boltz YAML sequence sections and intended to be consumed by Boltz combiner/predictor nodes.

## Troubleshooting
- Protein sequence is required: ensure the FASTA input is provided and not empty.
- Invalid FASTA format: include a valid sequence; headers are optional but must start with '>' if present.
- MSA not applied: confirm the A3M is provided as the correct type or leave it blank to use 'empty'.
- Modifications not appearing: verify each line follows 'position:ccd_code' and that positions are integers.
- Unexpected chain IDs: confirm chain_id is a single identifier and multiple_chains is comma-separated without spaces or empty entries.
