# PDB To FASTA

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Converts a protein structure in PDB text format into one or more FASTA protein sequences. You can select a specific chain or extract all chains, and optionally control the FASTA header formatting.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/PDBToFastaNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a PDB file/string and need the corresponding amino acid sequence(s) for downstream tools like alignment, MSA generation, or structure prediction. Provide the raw PDB text, choose a chain (or leave empty for all), and configure header options if needed. The node returns a single FASTA-formatted string containing one or more sequences.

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
<tr><td style="word-wrap: break-word;">pdb_string</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The complete PDB file contents as a string. The node parses ATOM records to extract residues.</td><td style="word-wrap: break-word;">ATOM      1  N   MET A   1 ... (full PDB text)</td></tr>
<tr><td style="word-wrap: break-word;">chain_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Chain identifier to extract (e.g., A). Leave empty to extract all chains present.</td><td style="word-wrap: break-word;">A</td></tr>
<tr><td style="word-wrap: break-word;">include_header</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, includes a FASTA header line (>) for each sequence.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">header_prefix</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Prefix used to build default headers when no custom header is provided. The final header becomes >{header_prefix}{chain}_Protein.</td><td style="word-wrap: break-word;">Chain_</td></tr>
<tr><td style="word-wrap: break-word;">custom_header</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional custom header text. If provided, it replaces the default header format.</td><td style="word-wrap: break-word;">MyProtein_Design</td></tr>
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
<tr><td style="word-wrap: break-word;">fasta</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">FASTA-formatted sequence(s) extracted from the input PDB. If multiple chains are extracted, they are concatenated one after another, each optionally with its own header. Sequences are wrapped to 60 characters per line.</td><td style="word-wrap: break-word;">>Chain_A_Protein MSEQUENCE... >Chain_B_Protein ASEQUENCE...</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Only standard amino acid residues listed in the internal mapping are converted; other residue names are skipped or mapped to X where applicable.
- Parsing relies on PDB ATOM records and standard column positions for residue name, chain ID, and residue number.
- If chain_id is empty, all chains in the PDB will be extracted and returned in a single FASTA string.
- Headers: if include_header is true and custom_header is provided, the header becomes >{custom_header}. Otherwise defaults to >{header_prefix}{chain}_Protein.
- Residue de-duplication is performed using residue numbers to avoid repeating a residue across multiple atoms.
- Sequence lines are wrapped at 60 characters to maintain standard FASTA formatting.

## Troubleshooting
- Empty or generic message like 'No valid protein sequences found.': Ensure the PDB contains ATOM records for protein chains and that the chain_id matches an existing chain.
- Wrong or missing chain: Verify the chain identifier exists in the PDB (e.g., A, B) and is not a whitespace or alternate ID.
- Unexpected residues (e.g., MSE, HETATM): Non-standard residues may be skipped or mapped as unknown; consider normalizing residues or editing the PDB.
- Malformed PDB columns: If columns are not properly aligned, residue names or chain IDs may not be parsed; reformat or validate the PDB file.
- Multiple models or alternate locations: The node does not select models explicitly; ensure the PDB content corresponds to the intended model and altlocs.
- No headers in output: Set include_header to true or provide a custom_header to include header lines.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/PDBToFastaNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

