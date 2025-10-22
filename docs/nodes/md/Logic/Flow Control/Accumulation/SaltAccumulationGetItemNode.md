# Accumulation Get Item

Retrieves a single element from an Accumulation at the specified index. The node expects an ACCUMULATION object (a collection produced by Salt list/accumulation nodes) and returns the item stored at that position. If the index is invalid or the structure is missing, it returns None.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationGetItemNode.png)

## Usage

Use this node when you have built up a list of values using Accumulate or converted a list into an Accumulation, and you need to access a specific element by its index. It fits into workflows that iterate over or selectively extract items from dynamic lists (e.g., selecting the first item, last item via negative index, or a specific position).

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation container holding a list of items under the 'accum' key. Typically produced by Accumulate or List to Accumulation nodes. | An ACCUMULATION holding items, e.g., values previously added via Accumulate |
| index| True| INT | Zero-based index of the item to retrieve. Supports negative indices (e.g., -1 for the last item) as long as they are within bounds. | 0 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| item| WILDCARD | The item at the specified index from the accumulation. Type matches the stored element (e.g., STRING, INT, IMAGE, etc.). Returns None if out of range or invalid. | Depends on stored type, e.g., a STRING like "example", or an INT like 3 |

## Important Notes
- This node expects a valid ACCUMULATION object with an internal 'accum' list.
- If the index is out of range or the 'accum' key is missing, the node returns None.
- Negative indexing is supported (e.g., -1 = last element) as long as it resolves to a valid position.
- The returned type is WILDCARD and will match whatever was stored in the accumulation.
- Providing a non-ACCUMULATION value may cause errors—ensure inputs originate from compatible nodes like Accumulate or List to Accumulation.

## Troubleshooting
- Returned value is None: The index may be out of bounds or the accumulation is empty; verify length first using Accumulation Get Length.
- Unexpected errors: Ensure the input is a proper ACCUMULATION (not a plain list or other type). Convert with List to Accumulation if needed.
- Wrong element retrieved: Confirm the index value being passed (watch for off-by-one errors or negative indices).
- Pipeline passes different types: Since output is WILDCARD, ensure downstream nodes can handle the actual type stored at that index.
