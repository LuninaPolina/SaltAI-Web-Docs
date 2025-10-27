# Load FASTA

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Loads a FASTA sequence string into the workflow. It accepts a multiline text input containing one or more FASTA records and makes it available to downstream nodes that consume FASTA. The node does not modify or validate the content—it simply passes the provided FASTA text through.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/LoadFastaNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the beginning of a protein modeling or analysis workflow to provide sequence data in FASTA format. Paste or programmatically supply your FASTA text here, then connect its output to nodes that require FASTA (e.g., structure prediction, sequence processing, or FASTA combination nodes).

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
<tr><td style="word-wrap: break-word;">fasta_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Multiline text containing FASTA-formatted sequence(s). Each record should start with a header line beginning with '>' followed by sequence lines.</td><td style="word-wrap: break-word;">>seq1 MKTFFVAGVILLLTGCVA >seq2 GASQQQQQQVVVVVVVVV</td></tr>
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
<tr><td style="word-wrap: break-word;">sequence.fasta</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">The provided FASTA content, unchanged, for use by downstream nodes.</td><td style="word-wrap: break-word;">>my_protein MGDVEKGKKIFIMKCSQCHTVEKGGKHKTGPNLHGLFGRKTGQAPGYSYTAANKNKGIIW</td></tr>
</tbody>
</table>
</div>

## Important Notes
- FASTA content is not validated here—ensure headers start with '>' and sequences contain valid characters expected by downstream tools.
- You can include multiple FASTA records; downstream nodes should handle them according to their own requirements.
- This node does not assign IDs or metadata; it outputs the raw FASTA string.
- Line breaks are preserved; keep formatting consistent to avoid downstream parsing issues.

## Troubleshooting
- FASTA not recognized downstream: Ensure each record has a proper header line starting with '>' and that there are no extra spaces or hidden characters.
- Empty or blank output usage: Provide non-empty FASTA content; some downstream nodes may error on empty input.
- Unexpected characters in sequences: Remove whitespace within sequence lines (other than line breaks) and ensure only valid amino acid letters are used for protein workflows.
- Downstream node expects a single record: Limit the input to one FASTA record or split/prepare content accordingly before connecting.
