# A3M Combiner

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Merges up to five A3M MSA dictionaries into a single combined A3M output. Optionally prefixes chain IDs per input to avoid naming collisions and automatically resolves any remaining duplicates by appending numeric suffixes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/A3MCombinerNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have multiple A3M (MSA) inputs and need a single, consolidated A3M dictionary for downstream structure prediction or analysis. Connect any subset of the a3m_1–a3m_5 inputs. Enable prefix_chains if different inputs reuse the same chain IDs to maintain uniqueness.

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
<tr><td style="word-wrap: break-word;">a3m_1</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">First A3M MSA dictionary. Keys are chain or sequence IDs; values are A3M-formatted MSA strings.</td><td style="word-wrap: break-word;">{"A": "\n>sequence1\nMKT...\n>sequence2\nMKP..."}</td></tr>
<tr><td style="word-wrap: break-word;">a3m_2</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Second A3M MSA dictionary to combine.</td><td style="word-wrap: break-word;">{"B": "\n>sequence1\nAAK..."}</td></tr>
<tr><td style="word-wrap: break-word;">a3m_3</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Third A3M MSA dictionary to combine.</td><td style="word-wrap: break-word;">{"A": "\n>seqX\nGGT..."}</td></tr>
<tr><td style="word-wrap: break-word;">a3m_4</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Fourth A3M MSA dictionary to combine.</td><td style="word-wrap: break-word;">{"C": "\n>seq1\nTTT..."}</td></tr>
<tr><td style="word-wrap: break-word;">a3m_5</td><td>False</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">Fifth A3M MSA dictionary to combine.</td><td style="word-wrap: break-word;">{"D": "\n>seq1\nPPP..."}</td></tr>
<tr><td style="word-wrap: break-word;">prefix_chains</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, prefixes chain IDs with the input index (A3M1_, A3M2_, etc.) to prevent ID collisions across inputs.</td><td style="word-wrap: break-word;">true</td></tr>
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
<tr><td style="word-wrap: break-word;">combined_a3m</td><td style="word-wrap: break-word;">A3M</td><td style="word-wrap: break-word;">A single A3M dictionary containing all merged entries from the provided inputs with unique chain/sequence IDs.</td><td style="word-wrap: break-word;">{"A": "...", "A3M2_A": "...", "B": "..."}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- At least one A3M input must be provided; otherwise the node raises an error.
- If multiple inputs contain the same chain/sequence ID, the node ensures uniqueness by appending numeric suffixes (e.g., _1, _2).
- Enabling prefix_chains is recommended when inputs may share chain/sequence IDs; it will prefix IDs per input (A3M1_, A3M2_, etc.) before resolving any remaining conflicts.
- Inputs must be A3M dictionaries mapping IDs to A3M-formatted strings. Empty or non-dictionary inputs are ignored.
- The node does not alter A3M content; it only renames keys to maintain uniqueness.

## Troubleshooting
- Error: "At least one A3M input is required" — Connect at least one non-empty A3M dictionary to a3m_1–a3m_5.
- Unexpected chain ID collisions or overwrites — Enable prefix_chains to auto-prefix IDs per input and avoid conflicts.
- Missing entries in the output — Ensure each connected input is a valid dictionary with string keys and A3M-formatted string values.
- Downstream node rejects output type — Verify the consumer expects an A3M dictionary, not raw text.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Biotech Utils/A3MCombinerNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

