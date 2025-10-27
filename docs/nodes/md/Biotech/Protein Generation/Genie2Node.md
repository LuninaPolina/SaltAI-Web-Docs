# Genie 2

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Generates protein structures using the Genie 2 diffusion model. Supports two modes: unconditional de novo generation over a length range, and motif scaffolding conditioned on an input PDB with a specified contig layout. Returns the designed structure and the extracted/used motif as PDB outputs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/Genie2Node.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to design proteins either from scratch (unconditional) or by scaffolding around a motif present in an input PDB (conditional). For unconditional generation, set min_length, max_length, and length_step, and leave input_pdb empty; contigs will be ignored. For motif scaffolding, provide input_pdb and define contigs describing fixed motif segments and flexible linkers; length_step is ignored in this mode.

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
<tr><td style="word-wrap: break-word;">checkpoint</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Model checkpoint to use. base/epoch.40 is recommended for unconditional generation; base/epoch.30 is recommended for motif scaffolding.</td><td style="word-wrap: break-word;">base/epoch.40</td></tr>
<tr><td style="word-wrap: break-word;">scale</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Sampling noise scale controlling diffusion stochasticity.</td><td style="word-wrap: break-word;">0.6</td></tr>
<tr><td style="word-wrap: break-word;">batch_size</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Number of samples processed per batch.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">min_length</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Minimum sequence length to consider (used in both modes; must be <= max_length).</td><td style="word-wrap: break-word;">100</td></tr>
<tr><td style="word-wrap: break-word;">max_length</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum sequence length to consider (used in both modes; must be >= min_length).</td><td style="word-wrap: break-word;">100</td></tr>
<tr><td style="word-wrap: break-word;">length_step</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Step size for sampling lengths between min_length and max_length. Used only for unconditional generation; ignored for motif scaffolding.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">contigs</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Contig specification for motif scaffolding. Define fixed motif residues and flexible regions; chain breaks are not supported and segments are sequentially connected. Single motif example: A367-372/10-10/A342-348. Multi-motif example: A367-372(B)/10-10/A342-348(A)/10-20/B342-348(A)/10-10/B367-372(B). Leave empty for unconditional generation.</td><td style="word-wrap: break-word;">A367-372/10-10/A342-348</td></tr>
<tr><td style="word-wrap: break-word;">seed</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Base random seed used for reproducible sampling.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">input_pdb</td><td>False</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Optional input PDB enabling motif scaffolding. If provided, contigs must be specified and length_step will be ignored.</td><td style="word-wrap: break-word;">uploaded_motif_structure.pdb</td></tr>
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
<tr><td style="word-wrap: break-word;">generation.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Generated protein structure(s).</td><td style="word-wrap: break-word;">design_0.pdb</td></tr>
<tr><td style="word-wrap: break-word;">motif.pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Motif PDB used/extracted during scaffolding, or the corresponding motif output for the generation.</td><td style="word-wrap: break-word;">design_0_motif.pdb</td></tr>
</tbody>
</table>
</div>

## Important Notes
- For unconditional generation, contigs is ignored and input_pdb must not be provided.
- For motif scaffolding, input_pdb is required and contigs must be a valid specification; length_step is ignored.
- min_length must be less than or equal to max_length.
- If the length range and step produce no values (empty range), the node will error.
- Chain breaks are not supported in contigs; all segments are connected sequentially.
- Batch size may need to be reduced if encountering memory constraints.

## Troubleshooting
- Error: Found 0 lengths between min_length and max_length with step length_step. Set a step that produces at least one length in the range.
- Error: For motif scaffolding, contigs must be provided. Ensure input_pdb is set and contigs is a valid non-empty string.
- Error: min_length > max_length. Adjust values so min_length <= max_length.
- Unexpected behavior in unconditional mode: contigs was specified but is ignored. Remove contigs or proceed knowing it has no effect.
- If runs are slow or time out for large length grids, reduce the number of sampled lengths by increasing length_step or narrowing the min/max range.
- Out-of-memory or resource issues: lower batch_size.
