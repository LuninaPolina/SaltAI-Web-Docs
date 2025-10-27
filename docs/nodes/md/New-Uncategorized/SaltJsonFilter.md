# JSON: Filter

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Filters JSON data based on a key-value criterion. Designed to work on arrays of objects, returning only items whose specified key matches the value according to the chosen mode (equals, contains, starts_with, ends_with). If the input is not a list or the key is empty, it passes the data through unchanged.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltJsonFilter.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to pare down arrays of JSON objects from APIs or prior nodes. Typical workflow: provide a JSON array (object list), select the key to inspect, specify the value to compare against, and choose how to compare (exact match or string-based checks). Ideal for narrowing datasets before further processing or visualization.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| json_data| True| WILDCARD | JSON data to filter. Accepts a parsed JSON structure (preferably a list of objects) or a JSON string representing such a list. | [{"type": "cat", "age": 2}, {"type": "dog", "age": 5} ] |
| filter_key| True| STRING | The object key to filter by. If empty, the input is returned unchanged. | type |
| filter_value| True| WILDCARD | The value to compare against the value found at filter_key in each object. Used with the selected filter mode. | cat |
| filter_mode| True| equals \| contains \| starts_with \| ends_with | How to compare values: equals (exact match), contains (substring), starts_with, ends_with (string prefix/suffix checks). | equals |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| filtered_data| WILDCARD | The filtered JSON data. Typically a list containing only the objects that matched the criterion. If input was not a list or key was empty, returns the original data. | [{"type": "cat", "age": 2}] |

## Important Notes
- This node primarily filters lists of objects; if the input is not a list, it returns the input unchanged.
- If json_data is a JSON string, it will be parsed automatically; invalid JSON will cause a passthrough of the original input.
- Items that are not objects (dicts) or do not contain the specified filter_key are ignored (not included in the result).
- equals uses native equality; contains, starts_with, and ends_with convert both sides to strings before comparison.
- If filter_key is empty, no filtering occurs and the input is returned.
- On any processing error, the node logs an error and returns the original input unmodified.

## Troubleshooting
- No items are returned: confirm json_data is a list of objects and that filter_key exists in those objects.
- Filtering has no effect: ensure filter_key is not empty and matches the exact key names (case-sensitive).
- String matching behaves unexpectedly: remember contains/starts_with/ends_with perform string comparisons; convert or adjust values accordingly.
- Received unchanged output: check that the input is a list and the JSON string (if provided) is valid and parses to a list.
- Unexpected types in comparison: for equals, ensure the types match (e.g., number vs string) for an exact equality.
