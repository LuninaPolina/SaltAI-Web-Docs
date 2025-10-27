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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a3m_1| False| A3M | First A3M MSA dictionary. Keys are chain or sequence IDs; values are A3M-formatted MSA strings. | {"A": "\n>sequence1\nMKT...\n>sequence2\nMKP..."} |
| a3m_2| False| A3M | Second A3M MSA dictionary to combine. | {"B": "\n>sequence1\nAAK..."} |
| a3m_3| False| A3M | Third A3M MSA dictionary to combine. | {"A": "\n>seqX\nGGT..."} |
| a3m_4| False| A3M | Fourth A3M MSA dictionary to combine. | {"C": "\n>seq1\nTTT..."} |
| a3m_5| False| A3M | Fifth A3M MSA dictionary to combine. | {"D": "\n>seq1\nPPP..."} |
| prefix_chains| False| BOOLEAN | If true, prefixes chain IDs with the input index (A3M1_, A3M2_, etc.) to prevent ID collisions across inputs. | true |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| combined_a3m| A3M | A single A3M dictionary containing all merged entries from the provided inputs with unique chain/sequence IDs. | {"A": "...", "A3M2_A": "...", "B": "..."} |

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

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Biotech Utils/A3MCombinerNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

