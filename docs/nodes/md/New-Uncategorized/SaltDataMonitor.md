# Data Monitor

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

A multipurpose output node for visualizing, transforming, and forwarding data. It can either pass through incoming data (optionally type-converted) or evaluate user-entered text as data, including simple formulas. Supports auxiliary inputs and placeholder replacement to dynamically compose outputs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltDataMonitor.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of, or within, a workflow to inspect values and forward them in a desired type. Connect any data to Passthrough to view and convert it, or leave Passthrough empty to generate data from the Text field (optionally using placeholders and a FORMULA expression). Auxiliary inputs can be injected into the text/passthrough using placeholders like %aux%, %aux2%, etc., enabling dynamic expressions.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| text| True| STRING | Free-form text to display or to convert into the specified output_type when Passthrough is not connected. Supports placeholders (%aux%, %aux2%, ...). Can also be used as a Python expression when output_type is FORMULA. | 3 * (%aux% + 2) |
| output_type| True| ENUM[ANY, STRING, INT, FLOAT, BOOLEAN, LIST, TUPLE, DICT, JSON, FORMULA] | Determines how the Passthrough/Text is converted before being forwarded. | FLOAT |
| passthrough| False| ANY (WILDCARD) | Optional data to visualize and forward. If provided, it takes precedence over Text. Supports placeholder replacement unless the value is a tensor (then it is forwarded as-is). | [1, 2, 3] |
| aux| False| ANY (WILDCARD) | Auxiliary value available as %aux% for placeholder replacement inside Text or Passthrough. | 5 |
| aux2| False| ANY (WILDCARD) | Second auxiliary value, accessible via %aux2%. | 10 |
| aux3| False| ANY (WILDCARD) | Third auxiliary value, accessible via %aux3%. | true |
| aux4| False| ANY (WILDCARD) | Fourth auxiliary value, accessible via %aux4%. | {"k":"v"} |
| aux5| False| ANY (WILDCARD) | Fifth auxiliary value, accessible via %aux5%. | [4,5,6] |
| unique_id| False| UNIQUE_ID (hidden) | Internal identifier for logging/trace. Not user-editable. | auto-assigned |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| output| ANY (WILDCARD) | The processed value from Passthrough or Text, converted according to output_type. | 3.14 |

## Important Notes
- • When Passthrough is connected, the node displays a preview and forwards the converted Passthrough value. If Passthrough is not connected, it processes the Text instead.
- • Placeholder replacement: %aux%, %aux2%, %aux3%, %aux4%, %aux5% are replaced case-insensitively with the string form of the corresponding Aux inputs. If Passthrough is a tensor, it bypasses string conversion and placeholders are not applied.
- • output_type behaviors: ANY (forward as-is), STRING (to string), INT (to integer), FLOAT (to float), BOOLEAN (to bool), LIST (wrap/convert to list), TUPLE (wrap/convert to tuple), DICT (convert to dict; expects a mapping/iterable of pairs or parseable structure), JSON (parse valid JSON to a Python object), FORMULA (evaluate Text/Passthrough as a Python expression after placeholder replacement).
- • For some scalar values, the node encapsulates them to ensure correct UI display and safe forwarding to downstream nodes that iterate over sequences.
- • JSON requires valid JSON; FORMULA evaluates a Python expression after placeholders are replaced. Use with care as invalid expressions will error.
- • If conversion fails (e.g., non-numeric to INT), the node logs an error and returns the unconverted input where possible.

## Troubleshooting
- • JSON decode error: Ensure the Text/Passthrough contains valid JSON (e.g., keys quoted, proper commas) when output_type is JSON.
- • Type conversion failed: Verify the content can be converted to the selected output_type (e.g., 'abc' cannot be INT). Switch output_type to STRING or correct the input.
- • FORMULA evaluation error: Check your expression syntax and that placeholders resolve to appropriate values. Example: use %aux% in the Text and ensure Aux is provided.
- • Placeholders not replaced: Confirm you used %aux%, %aux2%, etc., exactly (case-insensitive). Note that placeholder replacement is skipped when Passthrough is a tensor.
- • Empty output when using Passthrough: If the replaced Passthrough becomes an empty string, the node returns an empty string. Provide content or adjust placeholders.
- • Unexpected boolean results: BOOLEAN uses Python truthiness (non-empty strings/lists evaluate to True). If you need strict parsing, convert from STRING or use a custom condition.
