# PDB Fixer

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Replaces the residue identities of a specific chain in one or more PDB structures using a provided FASTA sequence. It maps 1-letter amino acid codes from the FASTA to 3-letter residue names and updates all matching atoms in the target chain. If the FASTA length differs from the chain length, it replaces as many residues as possible and leaves the rest unchanged.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/PdbFixerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to reconcile or retarget a chain sequence in a PDB to a desired sequence, such as preparing RFdiffusion outputs for ProteinMPNN or aligning a designed sequence to a structural scaffold. Typical workflow: load or generate PDB(s) -> prepare/compose target FASTA -> run PDB Fixer to apply the sequence to a chosen chain -> continue with downstream modeling, design, or validation.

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
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">One or more PDB structures to modify, provided as a dictionary mapping names to PDB text contents.</td><td style="word-wrap: break-word;">{"design_001.pdb": "ATOM ...", "design_002.pdb": "ATOM ..."}</td></tr>
<tr><td style="word-wrap: break-word;">fasta</td><td>True</td><td style="word-wrap: break-word;">FASTA</td><td style="word-wrap: break-word;">FASTA-formatted sequence that will replace the target chain’s sequence. Only the sequence lines are used; headers are ignored.</td><td style="word-wrap: break-word;">>target_chain GSSGVTLYQL...K</td></tr>
<tr><td style="word-wrap: break-word;">target_chain</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Single-letter chain identifier in the PDB to be replaced (e.g., B).</td><td style="word-wrap: break-word;">B</td></tr>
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
<tr><td style="word-wrap: break-word;">fixed_pdb</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary of PDB contents with the target chain’s residue names updated according to the FASTA sequence.</td><td style="word-wrap: break-word;">{"design_001.pdb": "ATOM ... (with updated residue names)", "design_002.pdb": "ATOM ..."}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Sequence length mismatches are allowed: the node replaces residues up to the shorter of (FASTA length, chain length) and leaves remaining residues unchanged.
- Only residue identities (3-letter names) are changed; atom coordinates, residue numbering, and chain IDs are preserved.
- Unknown or unsupported amino acids in the FASTA are skipped for replacement at that position, keeping the original residue name.
- The target chain must exist in the input PDB; otherwise, processing fails for that PDB.
- Input PDB(s) must be provided as a non-empty dictionary of name->PDB content; empty inputs will raise an error.
- FASTA must contain at least one non-empty sequence line; headers are permitted and ignored.

## Troubleshooting
- Chain not found error: Ensure the target_chain matches an existing chain ID in the PDB (e.g., A, B). Check for whitespace or case issues.
- No sequence found in FASTA: Confirm that your FASTA contains sequence lines beneath any header (lines not starting with '>').
- Unexpected amino acids not replaced: Verify that the FASTA uses standard 1-letter amino acid codes; uncommon letters will be left unchanged.
- Length mismatch warning: If the FASTA is shorter/longer than the chain, consider trimming or padding your sequence to match the chain residue count if complete replacement is required.
- Empty or invalid PDB input: Provide a non-empty dictionary with valid PDB text for each entry; skip entries with empty content.
