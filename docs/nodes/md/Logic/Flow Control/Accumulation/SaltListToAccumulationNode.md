# List to Accumulation

Converts a value or a standard list into the SALT ACCUMULATION structure used by accumulation-based nodes. If the input is a list, its elements become the accumulation payload; if it’s a single value, it becomes a single-item accumulation. Ensures downstream nodes consistently receive an ACCUMULATION type.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltListToAccumulationNode.png)

## Usage

Use this node to initialize or adapt data for SALT accumulation workflows. Place it before nodes like Accumulation Head/Tail/Get Item/Set Item when your source data is a regular list or a single value.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| list| True| WILDCARD | The data to convert. Lists are passed through as accumulation contents; single values are wrapped into a one-item accumulation. | ['a', 'b', 'c'] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| accumulation| ACCUMULATION | An accumulation object containing items under the 'accum' key, suitable for all SALT accumulation nodes. | {'accum': ['a', 'b', 'c']} |

## Important Notes
- **ACCUMULATION format**: Output shape is {"accum": [...]}.
- **Single value input**: Non-list inputs are wrapped as a single item, e.g., 5 -> {"accum": [5]}.
- **None handling**: Passing None results in {"accum": [None]}.
- **Avoid double-wrapping**: Do not pass an existing ACCUMULATION into this node; it will be wrapped as a single item.
- **Sequence types**: Only Python lists are expanded; other sequence types (e.g., tuples) are treated as single values unless converted to lists first.
- **Error fallback**: On internal errors, returns an empty accumulation {"accum": []}.

## Troubleshooting
- **Downstream expects ACCUMULATION but errors**: Ensure the value/list was converted with this node before reaching accumulation-only nodes.
- **Unexpected single-item accumulation**: Confirm the input was a Python list; tuples or other types are wrapped as one item.
- **Empty accumulation output**: Check upstream logs or values; the node returns {"accum": []} on exceptions.
- **Accidentally wrapped an ACCUMULATION**: If the output looks like {"accum": [{"accum": [...]}]}, remove this node for that branch or convert with Accumulation to List first.
