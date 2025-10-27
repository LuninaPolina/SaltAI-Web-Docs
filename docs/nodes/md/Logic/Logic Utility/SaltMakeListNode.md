# Make List

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a list from multiple inputs. Only connected inputs are included, and the output is a list that can contain values of any type.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Logic Utility/SaltMakeListNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to bundle several individual values into a single list for downstream processing (e.g., iterating over items, batching inputs, or passing grouped values to another node). Connect value1 (required) and any additional value sockets you need; unconnected sockets are ignored.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| value1| True| WILDCARD | First value to include in the list. Must be connected. | 42 |
| value2| False| WILDCARD | Optional additional value to include in the list. | alpha |
| value3| False| WILDCARD | Optional additional value to include in the list. | 3.14 |
| value4| False| WILDCARD | Optional additional value to include in the list. | True |
| value5| False| WILDCARD | Optional additional value to include in the list. | {'key': 'value'} |
| value6| False| WILDCARD | Optional additional value to include in the list. | [1, 2, 3] |
| value7| False| WILDCARD | Optional additional value to include in the list. | beta |
| value8| False| WILDCARD | Optional additional value to include in the list. | None |
| value9| False| WILDCARD | Optional additional value to include in the list. | gamma |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| list| WILDCARD (as list) | A list containing all connected input values in order (value1, value2, ..., value9). | ['alpha', 'beta', 'gamma'] |

## Important Notes
- Only connected inputs are included in the output list; unconnected sockets are skipped.
- Inputs accept any type (WILDCARD), and mixed types in the resulting list are supported.
- The maximum number of inputs available is value1 through value9 (9 total).
- Output is a single list; downstream nodes expecting a list should connect to this output.

## Troubleshooting
- If the output list is empty, ensure value1 is connected; it is required.
- If an expected item is missing from the list, confirm that the corresponding value socket is connected.
- If downstream nodes reject the output, verify they accept lists and can handle mixed-value types.
