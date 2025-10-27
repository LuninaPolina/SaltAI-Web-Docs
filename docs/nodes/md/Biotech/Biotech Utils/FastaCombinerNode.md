# FastaCombinerNode

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Combines up to five FASTA inputs into a single FASTA output. It concatenates the provided FASTA strings in slot order, trims surrounding whitespace, and inserts a newline between parts when needed. At least one FASTA input must be provided.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/FastaCombinerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have multiple FASTA records or batches (e.g., separate chains or sequences) that need to be merged into one combined FASTA for downstream tools such as structure prediction or alignment workflows. Connect any subset of the fasta_1 to fasta_5 inputs; the node will concatenate them in order and output a single FASTA blob.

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
<tr><td style="word-wrap: break-word;">fasta_1</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">First FASTA sequence or set of sequences to include. Can contain one or multiple FASTA records.</td><td style="word-wrap: break-word;">>seqA ACDEFGHIK </td></tr>
<tr><td style="word-wrap: break-word;">fasta_2</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Second FASTA sequence(s) to include. Optional.</td><td style="word-wrap: break-word;">>seqB LMNPQRSTV </td></tr>
<tr><td style="word-wrap: break-word;">fasta_3</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Third FASTA sequence(s) to include. Optional.</td><td style="word-wrap: break-word;">>seqC WYACDEFGH </td></tr>
<tr><td style="word-wrap: break-word;">fasta_4</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Fourth FASTA sequence(s) to include. Optional.</td><td style="word-wrap: break-word;">>seqD IKLMNPQRS </td></tr>
<tr><td style="word-wrap: break-word;">fasta_5</td><td>False</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Fifth FASTA sequence(s) to include. Optional.</td><td style="word-wrap: break-word;">>seqE TVWYACDEF </td></tr>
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
<tr><td style="word-wrap: break-word;">combined_fasta</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">Single concatenated FASTA containing all provided inputs in order, with correct line breaks between sections.</td><td style="word-wrap: break-word;">>seqA ACDEFGHIK >seqB LMNPQRSTV </td></tr>
</tbody>
</table>
</div>

## Important Notes
- At least one FASTA input must be non-empty; otherwise the node raises an error.
- Inputs are concatenated in numeric slot order: fasta_1, fasta_2, fasta_3, fasta_4, fasta_5.
- The node trims leading/trailing whitespace of each input and ensures a single newline separates adjacent parts if the prior part does not already end with a newline.
- No validation of FASTA headers or sequence characters is performed; ensure each record starts with '>' and lines follow FASTA conventions.
- Multi-record FASTA blobs are supported for each input; the node simply concatenates them.
- No deduplication, sorting, or reformatting is applied beyond basic trimming and newline handling.
- Maximum of five inputs; leave unused inputs blank.

## Troubleshooting
- Error: 'At least one FASTA input is required' – Provide at least one non-empty FASTA in any of the inputs.
- Unexpected formatting (missing or extra blank lines) – Ensure each input ends with an appropriate newline or rely on the node’s automatic single newline insertion between concatenated parts.
- Downstream tool rejects output – Verify that each record in your inputs has a valid FASTA header (starts with '>') and that sequence lines contain valid characters.
- Duplicate headers after merge – Rename headers in source inputs before combining to avoid ambiguity.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/FastaCombinerNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

