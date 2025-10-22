# Accumulation Tail

Returns the tail (all items except the first) of an accumulation. If the accumulation has fewer than two items or is invalid, it returns an empty accumulation. Designed to operate on the ACCUMULATION structure used by Salt list/logic nodes.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationTailNode.png)

## Usage

Use this node when you need to drop the first element of an accumulated sequence and continue processing the remainder. Commonly placed after nodes that build or convert to an ACCUMULATION (e.g., Accumulate, List to Accumulation) to iterate through or partition sequences.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation to process. Must be a dict-like structure with key 'accum' containing a list of items. | {'accum': [1, 2, 3]} |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| tail| WILDCARD | The tail of the input accumulation (all elements after the first), returned as an accumulation-compatible object. | {'accum': [2, 3]} |

## Important Notes
- The node expects an ACCUMULATION object (a dict with key 'accum' mapping to a list).
- If the input accumulation has 0 or 1 items, the node returns an empty accumulation: {"accum": []}.
- Even though the output type is marked as WILDCARD, the actual structure returned is an accumulation-compatible dict: {"accum": [...]}.
- If the input is not a valid accumulation, the node safely returns an empty accumulation.

## Troubleshooting
- If you always get an empty tail, verify the input is a proper ACCUMULATION with more than one element.
- If downstream nodes expect ACCUMULATION but fail, ensure you pass the output directly without unpacking; it returns {"accum": [...]}.
- If the node appears to do nothing, check that the first element removal is intended and that your sequence truly contains multiple items.
