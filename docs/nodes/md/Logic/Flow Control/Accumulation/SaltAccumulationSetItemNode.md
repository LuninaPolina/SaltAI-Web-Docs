# Accumulation Set Item

Updates an item inside an accumulation at a specific zero-based index. The node expects an ACCUMULATION structure (a wrapped list) and replaces the element at the given position with the provided value. If the index is invalid or the structure is malformed, it leaves the accumulation unchanged.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationSetItemNode.png)

## Usage

Use this node when you need to modify a specific element within an accumulated list. Typically, you first build an accumulation using Accumulate or convert a list using List to Accumulation, then use Accumulation Set Item to update a particular entry before passing the result downstream.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation object that wraps a list of items (usually produced by Accumulate or List to Accumulation). | {"accum": ["a", "b", "c"]} |
| index| True| INT | Zero-based position of the item to replace within the accumulation. | 1 |
| value| True| WILDCARD | The new value to set at the specified index. Accepts any supported type. | "beta-updated" |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| accumulation| ACCUMULATION | The same accumulation object with the item at the given index replaced (or unchanged if an error occurred). | {"accum": ["a", "beta-updated", "c"]} |

## Important Notes
- Indexing is zero-based: index 0 refers to the first item.
- If the index is out of range or the input is not a valid ACCUMULATION, the node returns the original accumulation unchanged.
- This node mutates the provided accumulation in place; if other nodes reference the same accumulation object, they will see the updated value.
- The value input is WILDCARD; ensure downstream nodes can handle the type you set.
- Use Accumulation Get Length to validate index bounds before setting.

## Troubleshooting
- Index out of range: Verify the length with Accumulation Get Length and ensure the index is within bounds.
- Unexpected structure: Ensure the input comes from Accumulate or List to Accumulation so it has the required ACCUMULATION format.
- Downstream type issues: Confirm the value you set matches the expected type of nodes that consume the updated item.
- No visible change after execution: Remember the node leaves the accumulation unchanged on errors; check logs and validate index and structure.
