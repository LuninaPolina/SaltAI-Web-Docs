# LoadA3MNode

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Loads an A3M multiple sequence alignment (MSA) string and assigns it an identifier. Produces an A3M-typed output as a dictionary mapping the provided ID to the A3M content. Useful for injecting precomputed or external MSAs into workflows.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/LoadA3MNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you already have an A3M-formatted MSA and want to bring it into the pipeline for downstream tasks (e.g., structure prediction). Provide the full A3M text and an ID; the output can then be connected to nodes that accept A3M inputs.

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
<tr><td style="word-wrap: break-word;">a3m_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The full A3M MSA content as text. Multiline input is supported.</td><td style="word-wrap: break-word;">>seq1 ACDEFGHIKLM- >seq2 ACD-FGHIKLM- </td></tr>
<tr><td style="word-wrap: break-word;">a3m_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Identifier assigned to this A3M. Should be unique within the workflow and match the related sequence ID if applicable.</td><td style="word-wrap: break-word;">msa</td></tr>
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
<tr><td style="word-wrap: break-word;">msa.a3m</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">A dictionary mapping the provided A3M ID to the A3M string, suitable for downstream nodes that accept A3M inputs.</td><td style="word-wrap: break-word;">{'msa': '>seq1\\nACDEFGHIKLM-\\n>seq2\\nACD-FGHIKLM-\\n'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- IDs should be unique if multiple A3M inputs are used in the same workflow.
- If you have a corresponding protein sequence, the A3M ID should match the sequence ID expected downstream.
- The node expects valid A3M formatting; malformed input may cause downstream nodes to fail.
- Multiline text input is supported for the A3M content.

## Troubleshooting
- A3M not recognized downstream: Ensure the input is valid A3M format and that the downstream node accepts A3M type.
- Mismatched IDs between sequence and MSA: Set a3m_id to exactly match the sequence ID used elsewhere in the workflow.
- Unexpected overwrite or conflicts: Use unique a3m_id values when handling multiple MSAs in a pipeline.
