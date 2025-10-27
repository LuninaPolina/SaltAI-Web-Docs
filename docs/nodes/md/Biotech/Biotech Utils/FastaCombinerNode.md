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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| fasta_1| False| FASTA | First FASTA sequence or set of sequences to include. Can contain one or multiple FASTA records. | >seqA
ACDEFGHIK
 |
| fasta_2| False| FASTA | Second FASTA sequence(s) to include. Optional. | >seqB
LMNPQRSTV
 |
| fasta_3| False| FASTA | Third FASTA sequence(s) to include. Optional. | >seqC
WYACDEFGH
 |
| fasta_4| False| FASTA | Fourth FASTA sequence(s) to include. Optional. | >seqD
IKLMNPQRS
 |
| fasta_5| False| FASTA | Fifth FASTA sequence(s) to include. Optional. | >seqE
TVWYACDEF
 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| combined_fasta| FASTA | Single concatenated FASTA containing all provided inputs in order, with correct line breaks between sections. | >seqA
ACDEFGHIK
>seqB
LMNPQRSTV
 |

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

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Biotech Utils/FastaCombinerNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

