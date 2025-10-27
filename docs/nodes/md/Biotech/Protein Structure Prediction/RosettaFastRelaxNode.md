# Rosetta Fast Relax

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs Rosetta's FastRelax protocol on provided protein structures using their corresponding sequences. Accepts multiple sequences/structures and performs one or more relaxation cycles to improve local geometry and reduce clashes. Requires that FASTA record IDs match the PDB structure IDs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/RosettaFastRelaxNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use after obtaining predicted or designed structures (e.g., from Alphafold) to refine them with Rosetta FastRelax. Provide the original sequences in FASTA format and the corresponding structures; set relax_cycles to control refinement depth. Useful in pipelines where final structure quality and local geometry improvements are needed before downstream analysis or design.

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
<tr><td style="word-wrap: break-word;">fasta</td><td>True</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">FASTA-formatted sequence(s). If multiple sequences are provided, the FASTA record IDs must correspond to the IDs of the provided structures.</td><td style="word-wrap: break-word;">>proteinA MSEQNNTEMTFQIQRIYTKDISFEAPNAPHVF... >proteinB MGHHHHHHSSGVDLGTENLYFQSMASMTGGQQ...</td></tr>
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Protein structure(s) to relax. If multiple structures are provided, their IDs must match the FASTA record IDs.</td><td style="word-wrap: break-word;">{'proteinA': 'ATOM      1  N   MET A   1 ...\nATOM      2  CA  MET A   1 ...\nEND\n', 'proteinB': 'ATOM      1  N   MET A   1 ...\nEND\n'}</td></tr>
<tr><td style="word-wrap: break-word;">relax_cycles</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of FastRelax cycles to perform per structure. More cycles may yield better refinement at the cost of runtime.</td><td style="word-wrap: break-word;">3</td></tr>
<tr><td style="word-wrap: break-word;">debug</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, any error will stop execution. If false, the process attempts to continue even if some structures fail to relax.</td><td style="word-wrap: break-word;">True</td></tr>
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
<tr><td style="word-wrap: break-word;">structure.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Relaxed structure(s) as a mapping from IDs to PDB text. Keys correspond to input sequence/structure IDs.</td><td style="word-wrap: break-word;">{'proteinA': 'ATOM      1  N   MET A   1 ...\nATOM      2  CA  MET A   1 ...\nEND\n', 'proteinB': 'ATOM      1  N   MET A   1 ...\nEND\n'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- IDs must match: FASTA record IDs must correspond exactly to the IDs of the provided PDB structures.
- Runtime scales with both the number of sequences/structures and the relax_cycles value.
- When debug is true, any pose failing to relax will stop the entire job; set to false to continue processing other poses.
- Deterministic seeding is not currently exposed; results may vary run-to-run.
- This node calls a backend service; job duration may vary based on queue and input size.

## Troubleshooting
- Relaxation fails for some inputs: Set debug to false to allow other structures to continue, and verify sequence–structure ID correspondence and sequence alignment to the structure.
- Job times out or is very slow: Reduce relax_cycles or the number/size of inputs, and retry when backend load is lower.
- Output contains fewer structures than inputs: Check logs for failed poses (especially if debug=false) and ensure all input IDs match and structures are valid PDBs.
- Service error about inputs: Ensure FASTA is valid and multi-record formatting is correct; confirm PDB content is complete and not truncated.
