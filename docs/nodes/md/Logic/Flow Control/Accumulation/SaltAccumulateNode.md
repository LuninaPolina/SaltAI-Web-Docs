# Accumulate

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds up an accumulation list by appending incoming values over multiple executions. Accepts any data type as the value to add and maintains the accumulated values inside a special ACCUMULATION container. Safely handles None inputs and can start a new accumulation when none is provided.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulateNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to collect values over time or across branches in a graph. Feed the output ACCUMULATION back into the node's optional accumulation input to keep appending items. Pair with other accumulation nodes (e.g., Accumulation Head/Tail or Accumulation to List) to read or transform the collected values.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| to_add| True| WILDCARD | The value to append to the accumulation. Can be any type (text, number, image reference, object, etc.). If None, the node will not append and simply pass through or initialize an empty accumulation. | example string |
| accumulation| False| ACCUMULATION | An existing accumulation container to append to. If not provided, a new accumulation is started containing the to_add value (unless to_add is None). Must be the ACCUMULATION output from this or related nodes. | {'accum': [1, 2, 3]} |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| accumulation| ACCUMULATION | The updated accumulation container holding all previously accumulated items plus the new one (if any). Internally represented as a structure with an 'accum' list. | {'accum': ['first', 'second', 'third']} |

## Important Notes
- **ACCUMULATION type**: The output is a special container expected by other accumulation nodes; do not substitute a raw list unless intentionally wrapping it.
- **Order preserving**: Values are appended in the order received.
- **None handling**: If to_add is None, no new item is appended. If accumulation is also missing, an empty accumulation is returned.
- **Initialization**: To start accumulating, either leave accumulation unconnected or feed in a valid ACCUMULATION. The first non-None to_add initializes the list.
- **Type agnostic**: WILDCARD allows any data type; accumulated items can be heterogeneous.
- **Robustness**: On internal error, the node returns an empty accumulation to avoid breaking the graph.

## Troubleshooting
- **Output is an empty accumulation unexpectedly**: Check if to_add was None or an error occurred upstream. Ensure the node is receiving a non-None value.
- **Values not appending across steps**: Make sure the accumulation output is fed back into the node's accumulation input on subsequent executions.
- **Unexpected nesting (e.g., entire list treated as one item)**: You may have passed a raw list as accumulation instead of an ACCUMULATION container. Use outputs from accumulation nodes or convert via 'List to Accumulation'.
- **Cannot read items from ACCUMULATION**: Use companion nodes like Accumulation Head/Tail, Get Item, or Accumulation to List to access the contents.
- **Type mismatch warnings or no downstream compatibility**: Ensure downstream nodes expect WILDCARD or work with the ACCUMULATION type; convert to a standard list with 'Accumulation to List' when needed.
