# Accumulation Head

Retrieves the first element (head) from an ACCUMULATION list. If the accumulation is empty or invalid, it returns None. The node is variant-aware, so the output type matches the type of items stored in the accumulation.

![Preview](../../images/Logic/Flow Control/Accumulation/SaltAccumulationHeadNode.png)

## Usage

Use this node when you need to inspect or branch on the first item collected in an accumulation pipeline. It commonly follows nodes that build or transform an ACCUMULATION (e.g., Accumulate, List to Accumulation) to quickly access the lead element without modifying the collection.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| accumulation| True| ACCUMULATION | The accumulation container holding a list of items. Typically produced by Accumulate or List to Accumulation nodes. | An accumulation holding three images or texts (conceptually: an ACCUMULATION with items [item0, item1, item2]). |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| head| WILDCARD | The first item in the accumulation, or None if the accumulation is empty or malformed. | If the accumulation contains text items, the head will be a single text value; if it contains image objects, the head will be a single image object. |

## Important Notes
- The node returns None when the accumulation is empty or does not conform to the expected ACCUMULATION structure.
- The output type (WILDCARD) matches whatever item type is stored in the accumulation (e.g., text, number, image, etc.).
- Provide a valid ACCUMULATION created by compatible nodes; passing raw lists or other structures may result in a None output.

## Troubleshooting
- Head is None: Ensure the input is a valid ACCUMULATION produced by Accumulate or List to Accumulation, and that it contains at least one item.
- Unexpected output type: Check that all items added to the ACCUMULATION are of the expected type; WILDCARD will reflect the stored item type.
- Pipeline breaks after this node: Verify upstream nodes are correctly populating the accumulation and not filtering out all items.
