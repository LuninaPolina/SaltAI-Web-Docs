# Accumulation to List

Converts an ACCUMULATION object into a plain list. It extracts the internal items stored under the accumulation and returns them as a standard list type. If the input is invalid or empty, it returns an empty list.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationToListNode.png)

## Usage

Use this node when you have collected items over multiple steps using accumulation nodes (e.g., Accumulate) and you need a regular list for downstream processing or iteration. Commonly placed after building an accumulation to feed list-based nodes, formatters, or custom logic.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation container holding collected items. Typically produced by Accumulate or List to Accumulation nodes. | {'accum': ['item A', 'item B', 'item C']} |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| list| WILDCARD | The extracted list of items contained within the accumulation. Returns an empty list if input is invalid or empty. | ['item A', 'item B', 'item C'] |

## Important Notes
- If the input is not a proper ACCUMULATION object or is missing the internal 'accum' field, the node returns an empty list.
- Works best when paired with Accumulate, Accumulation Head/Tail, and List to Accumulation nodes in the SALT/Logic/Lists category.
- Output type is a standard list (WILDCARD), so ensure downstream nodes expect a list rather than an ACCUMULATION.

## Troubleshooting
- Output is an empty list: Verify the input is a valid ACCUMULATION object (e.g., comes from Accumulate or List to Accumulation) and contains items.
- Type mismatch downstream: Confirm the receiving node expects a list, not an ACCUMULATION. Use List to Accumulation if you need to convert back.
- Unexpected None or missing items: Check earlier steps where the accumulation was built; ensure items were actually added and not filtered out.
