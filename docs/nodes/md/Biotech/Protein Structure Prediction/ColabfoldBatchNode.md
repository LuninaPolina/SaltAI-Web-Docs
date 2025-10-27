# Colabfold Batch

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs ColabFold batch structure prediction given precomputed MSA results (A3M). For each input sequence, it submits the corresponding A3M to a backend service and returns ranked PDB structures. Note: This node is currently disabled and will raise an error if used.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/ColabfoldBatchNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use after obtaining MSA results via an upstream MSA search node (e.g., Colabfold Search). Provide a dict of A3M contents keyed by sequence identifiers. The node is intended to call a ColabFold batch inference service and return ranked structures for each sequence. Currently disabled; contact support if you need this feature enabled.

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
<tr><td style="word-wrap: break-word;">a3m</td><td>True</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">MSA search results as a dict mapping sequence IDs to their A3M-formatted alignment strings.</td><td style="word-wrap: break-word;">{"seq1": ">seq1\nACDE...\n>hit1\nACDE...", "seq2": ">seq2\nMKVL..."}</td></tr>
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
<tr><td style="word-wrap: break-word;">folding.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Ranked predicted structures as a dict mapping composite identifiers to PDB contents (e.g., seq_id_ranked_X).</td><td style="word-wrap: break-word;">{"seq1_ranked_1.pdb": "ATOM ...\nEND", "seq1_ranked_2.pdb": "ATOM ...\nEND"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Disabled**: This node is currently disabled and will raise a NotImplementedError advising to contact support.
- **Input format**: Expects a dict {sequence_id: a3m_content}. Each A3M should be valid and correspond to the intended sequence.
- **Batch behavior**: Processes each sequence’s A3M and aggregates outputs into a single dict keyed by sequence and rank.
- **External service dependency**: Execution relies on a backend ColabFold batch service; availability and performance depend on that service.
- **Runtime**: Structure prediction can be time-consuming; when enabled, jobs may run for many minutes per sequence.

## Troubleshooting
- **Node raises a disabled/NotImplemented error**: This feature is currently disabled. Contact support to request access.
- **Invalid A3M format**: Ensure each dict value is a valid A3M string (fasta-like blocks with aligned sequences). Re-run MSA search if needed.
- **Missing outputs or empty result**: Verify that each input sequence has a corresponding A3M and that the backend service is available.
- **Large inputs cause long runtimes**: Reduce the number of sequences per batch or simplify MSAs to shorten execution time.
