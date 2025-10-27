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
<tr><td style="word-wrap: break-word;">chain_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Primary chain identifier for the protein. If multiple copies are needed, add more in multiple_chains.</td><td style="word-wrap: break-word;">A</td></tr>
<tr><td style="word-wrap: break-word;">sequence</td><td>True</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Protein sequence in FASTA format. If a header is present, the node extracts a sequence name for metadata.</td><td style="word-wrap: break-word;">>my_protein MKTAYIAKQRQISFVKSHFSRQ...</td></tr>
<tr><td style="word-wrap: break-word;">msa</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Multiple sequence alignment in A3M format. If omitted or empty, the node sets MSA to 'empty'.</td><td style="word-wrap: break-word;">>seq1/1-200 MKTAYI---KQRQ... >seq2/1-200 MK-AYIAKQ-RQ...</td></tr>
<tr><td style="word-wrap: break-word;">modifications</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Residue-level modifications, one per line, using 'position:ccd_code'.</td><td style="word-wrap: break-word;">12:CYX 57:SEP</td></tr>
<tr><td style="word-wrap: break-word;">cyclic</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Marks the protein as cyclic when true.</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">multiple_chains</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Additional chain IDs for identical copies of the same protein, comma-separated.</td><td style="word-wrap: break-word;">B,C</td></tr>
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
<tr><td style="word-wrap: break-word;">protein_sequence</td><td style="word-wrap: break-word;">*</td><td style="word-wrap: break-word;">A list containing a single Boltz sequence object for a protein, including chain id(s), sequence, optional MSA, modifications, cyclic flag, and extracted sequence name metadata.</td><td style="word-wrap: break-word;">[{"protein": {"id": ["A","B"], "sequence": "MKTAYI...", "msa": "empty", "modifications": [{"position": 12, "ccd": "CYX"}], "_sequence_name": "my_protein", "cyclic": false}}]</td></tr>
</tbody>
</table>
</div>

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
