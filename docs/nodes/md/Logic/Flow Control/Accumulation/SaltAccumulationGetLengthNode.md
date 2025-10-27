# Accumulation Get Length

Returns the number of items stored inside an Accumulation. If the input is not a valid Accumulation or is missing its internal list, the node safely returns 0.

<img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationGetLengthNode.png" alt="Preview" style="max-width: 800px; width: 100%;" />

## Usage

Use this node to determine how many elements have been collected in an Accumulation, for example before iterating, branching logic based on size, or validating that upstream collection steps worked. Typically used after nodes like Accumulate or List to Accumulation.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The Accumulation object to inspect. Must be a valid Accumulation (a structure with an internal list of items). | {'accum': ['item1', 'item2', 'item3']} |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| length| INT | The number of items contained in the provided Accumulation. | 3 |

## Important Notes
- If the input is not a valid Accumulation or lacks the internal list, the node returns 0.
- This node is read-only; it does not modify the Accumulation.
- To use with regular lists, first convert them with List to Accumulation.

## Troubleshooting
- Length is 0 unexpectedly: Ensure the input is a proper Accumulation produced by nodes like Accumulate or List to Accumulation.
- Connected a plain list and got 0: Convert the list using List to Accumulation before this node.
- Intermittent 0 with dynamic data: Confirm that upstream nodes populate the Accumulation before this node executes.
