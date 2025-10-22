# Accumulation Get Length

Returns the number of items currently stored inside an ACCUMULATION. If the provided input is not a valid accumulation or lacks the expected structure, the node safely returns 0.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationGetLengthNode.png)

## Usage

Use this node when you need to know how many elements have been collected in an ACCUMULATION, typically after building it with Accumulate or converting from a list. It is useful for flow control, validation, or conditional branching based on the size of the collection.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation object whose length will be measured. It should be the output of nodes that create or manipulate accumulations (e.g., Accumulate, List to Accumulation). | An ACCUMULATION produced by 'Accumulate' or 'List to Accumulation' |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| length| INT | The number of items contained in the accumulation. Returns 0 if the input is invalid or empty. | 5 |

## Important Notes
- If the input is not a valid ACCUMULATION or does not contain the expected data, the node returns 0.
- This node expects an accumulation structure with an internal list; ensure upstream nodes produce a proper ACCUMULATION.
- The node is read-only; it does not modify the provided accumulation.

## Troubleshooting
- Length is always 0: Ensure the input is an ACCUMULATION, not a plain list or other type. Convert lists using 'List to Accumulation' first.
- Unexpected 0 after upstream changes: Verify the accumulation has items and that upstream nodes are appending to it correctly.
- Type mismatch errors upstream: Check that the node feeding into 'Accumulation Get Length' outputs ACCUMULATION, not WILDCARD or another type.
