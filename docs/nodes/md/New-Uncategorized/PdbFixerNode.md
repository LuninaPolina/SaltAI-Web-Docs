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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| pdb| True| PDB | One or more PDB structures to modify, provided as a dictionary mapping names to PDB text contents. | {"design_001.pdb": "ATOM ...", "design_002.pdb": "ATOM ..."} |
| fasta| True| FASTA | FASTA-formatted sequence that will replace the target chain’s sequence. Only the sequence lines are used; headers are ignored. | >target_chain GSSGVTLYQL...K |
| target_chain| True| STRING | Single-letter chain identifier in the PDB to be replaced (e.g., B). | B |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| fixed_pdb| PDB | Dictionary of PDB contents with the target chain’s residue names updated according to the FASTA sequence. | {"design_001.pdb": "ATOM ... (with updated residue names)", "design_002.pdb": "ATOM ..."} |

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
