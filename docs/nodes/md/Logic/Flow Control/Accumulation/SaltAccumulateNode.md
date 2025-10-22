# Accumulate

Accumulate adds a value to an accumulation container across steps in a workflow. It creates or updates an ACCUMULATION object (a container with an internal list) and skips adding None values. If an existing accumulation is provided, the value is appended; otherwise, a new accumulation is started.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulateNode.png)

## Usage

Use this node to build up a list of values over time (e.g., collecting outputs from a loop or sequence). Feed the returned accumulation forward into subsequent Accumulate nodes to append more items. Use related nodes like Accumulation to List to read the collected items or Accumulation Head/Tail to inspect parts.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| to_add| True| WILDCARD | The value to add to the accumulation. Any type is accepted, but downstream usage should expect consistent types. | hello world |
| accumulation| False| ACCUMULATION | An existing accumulation to append to. If omitted, a new accumulation is created. | {'accum': ['item1', 'item2']} |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| accumulation| ACCUMULATION | The updated accumulation object containing all collected items in order. | {'accum': ['item1', 'item2', 'hello world']} |

## Important Notes
- If to_add is None, the node does not add anything. It returns the existing accumulation or an empty accumulation if none exists.
- ACCUMULATION is a container with the structure {"accum": [...]}. Use nodes like Accumulation to List to extract the list.
- If accumulation is not an ACCUMULATION object (e.g., a plain list or another type), it will be wrapped together with to_add into a new accumulation list rather than flattened.
- Order is preserved: items are appended at the end.
- On internal errors, the node logs and returns an empty accumulation, which may reset your collection.

## Troubleshooting
- Collected list is unexpectedly empty: Ensure no error occurred earlier and that you are threading the same accumulation output forward. Also verify to_add is not None for all steps.
- Items are nested instead of flattened: Ensure you pass a proper ACCUMULATION object. Convert lists using List to Accumulation before passing them in.
- Not adding new items: Check that to_add is not None and that you're not inadvertently branching without reconnecting the returned accumulation.
- Downstream node type mismatches: Maintain consistent item types when accumulating if later nodes expect a specific type. Convert or validate before adding.
