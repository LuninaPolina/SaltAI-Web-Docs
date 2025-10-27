# Alphafold Initial Guess

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs an Alphafold-based refinement that uses an existing structure (PDB) as an initial guess for one or more sequences provided in FASTA format. Useful for repairing or refining models, preserving residue numbering when desired, and controlling AF2 recycle iterations. Outputs refined PDB structures and a scoring summary including key quality metrics.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Structure Prediction/AlphafoldInitialGuessNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have sequences and corresponding starting structures and want Alphafold to refine toward a plausible conformation using the initial guess. Typical workflow: prepare FASTA and matching PDB entries (IDs must correspond), choose whether to maintain residue numbering, set recycling and monomer behavior, then feed the outputs (refined PDBs and scores) into downstream analysis or relaxation steps.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| fasta| True| FASTA | One or more protein sequences. When multiple sequences are provided, record IDs must match the PDB record IDs. | >seq1
MGHHHHHHMSTN...
>seq2
MKTAYIAKQRQ... |
| pdb| True| PDB | One or more initial guess structures. When multiple, IDs must correspond exactly to the FASTA IDs. | {"seq1": "ATOM ...\nEND\n", "seq2": "ATOM ...\nEND\n"} |
| maintain_res_numbering| True| BOOLEAN | If true, attempts to preserve original residue numbering even when inputs are imperfect. If false, residues may be renumbered to resolve issues. | false |
| max_amide_dist| True| FLOAT | Maximum allowed distance (Å) between the carbon and nitrogen in an amide bond. Used to validate/fix backbone connectivity in the initial guess. | 3.0 |
| recycle| True| INT | Number of Alphafold recycle iterations to perform. Higher values can improve accuracy but increase runtime. | 3 |
| force_monomer| True| BOOLEAN | If true, constrains prediction to a monomeric state. | false |
| debug| True| BOOLEAN | If true, errors will raise and stop processing. If false, the process will try to continue even if some inputs fail. | true |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| folding.pdb| PDB | Refined structure(s) as a mapping from record ID to PDB content. | {"seq1_rank_1": "ATOM ...\nEND\n", "seq2_rank_1": "ATOM ...\nEND\n"} |
| score.sc| STRING | Scoring summary per design, typically including metrics such as RMSD, PAE, and pLDDT. | design_id	rmsd	pae	plddt
seq1_rank_1	1.8	5.2	89.3 |

## Important Notes
- IDs in FASTA and PDB must match when providing multiple entries; mismatches will cause failures or skipped items.
- Runtime scales with the number of sequences and the recycle parameter; large batches or high recycle counts increase processing time.
- Setting maintain_res_numbering=true preserves residue indices but may limit automated fixes when inputs have inconsistencies.
- The score output is a text table (STRING) and may include RMSD, PAE, and pLDDT; exact contents can vary with backend versions.
- Input PDBs should be consistent with sequences (length and composition); large discrepancies reduce refinement quality or cause errors.

## Troubleshooting
- Input ID mismatch: Ensure FASTA headers (e.g., >seq1) exactly match PDB keys (e.g., seq1).
- Invalid FASTA format: Confirm proper headers and sequence lines without illegal characters.
- PDB/sequence length mismatches: Verify that the initial PDB corresponds to the provided sequence; remove extra chains or residues if necessary.
- Excessive runtime: Reduce recycle count or process fewer sequences at once.
- Residue numbering issues: Try setting maintain_res_numbering=false to allow renumbering when the initial structure is inconsistent.
- Process stops on first error: Set debug=false to allow partial completion when some entries fail.
