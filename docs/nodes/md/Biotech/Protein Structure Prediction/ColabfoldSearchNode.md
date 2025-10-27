# Colabfold Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a ColabFold-style MSA (multiple sequence alignment) search for one or more protein sequences provided in FASTA format. Returns MSA results in A3M format, keyed by input sequence IDs. Note: This node is currently disabled and will raise an error if executed.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/ColabfoldSearchNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want to generate ColabFold-compatible MSA inputs (A3M) for downstream structure prediction workflows (e.g., Alphafold or other folding nodes). Provide one or multiple sequences in a single FASTA input; the node returns an A3M string per sequence ID. Since this node is disabled at present, consider using the general MSA Search node instead or contact support to enable.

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
<tr><td style="word-wrap: break-word;">fasta</td><td>True</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Protein sequence(s) in FASTA format. Multiple sequences can be provided; their record IDs will be used as keys in the output.</td><td style="word-wrap: break-word;">>seq1 MKTAYIAKQRQISFVKSHFSRQDILD...</td></tr>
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
<tr><td style="word-wrap: break-word;">msa.a3m</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">A dictionary mapping each input sequence ID to its MSA in A3M format.</td><td style="word-wrap: break-word;">{'seq1': '>seq1/1-120\nMKTAYIAKQRQISFVKSHF--SRQD...\n>homolog1/5-125\nMKTAFIAK-RQISFVKSHFASR--...\n'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Disabled**: This node is currently disabled and will raise an error if run. Contact support if you require this feature.
- **Input format**: Ensure sequences are valid protein FASTA; multiple records are supported in one input.
- **Output mapping**: Output keys mirror the FASTA record IDs. Keep IDs unique to avoid collisions.
- **Performance**: MSA searches can be time-consuming for long sequences or large databases; plan your workflow accordingly.
- **Alternatives**: Use the general MSA Search node if you need active MSA generation.

## Troubleshooting
- **Error: Node is disabled**: The node raises a NotImplementedError by design. Use the MSA Search node instead or contact support to enable ColabFold search.
- **Empty or invalid FASTA**: If no output is produced or preprocessing fails, verify FASTA formatting (header lines starting with '>', valid amino acid letters).
- **Mismatched IDs downstream**: If later nodes expect specific IDs, ensure your FASTA headers are stable and unique so the returned A3M keys align with downstream expectations.
- **Large inputs take long**: For long sequences or many sequences, consider batching smaller inputs to manage runtime.
