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

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">text</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Free-form text to display or to convert into the specified output_type when Passthrough is not connected. Supports placeholders (%aux%, %aux2%, ...). Can also be used as a Python expression when output_type is FORMULA.</td><td style="word-wrap: break-word;">3 * (%aux% + 2)</td></tr>
<tr><td style="word-wrap: break-word;">output_type</td><td>True</td><td style="word-wrap: break-word;">ENUM[ANY, STRING, INT, FLOAT, BOOLEAN, LIST, TUPLE, DICT, JSON, FORMULA]</td><td style="word-wrap: break-word;">Determines how the Passthrough/Text is converted before being forwarded.</td><td style="word-wrap: break-word;">FLOAT</td></tr>
<tr><td style="word-wrap: break-word;">passthrough</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Optional data to visualize and forward. If provided, it takes precedence over Text. Supports placeholder replacement unless the value is a tensor (then it is forwarded as-is).</td><td style="word-wrap: break-word;">[1, 2, 3]</td></tr>
<tr><td style="word-wrap: break-word;">aux</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Auxiliary value available as %aux% for placeholder replacement inside Text or Passthrough.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Second auxiliary value, accessible via %aux2%.</td><td style="word-wrap: break-word;">10</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Third auxiliary value, accessible via %aux3%.</td><td style="word-wrap: break-word;">true</td></tr>
<tr><td style="word-wrap: break-word;">aux4</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Fourth auxiliary value, accessible via %aux4%.</td><td style="word-wrap: break-word;">{"k":"v"}</td></tr>
<tr><td style="word-wrap: break-word;">aux5</td><td>False</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">Fifth auxiliary value, accessible via %aux5%.</td><td style="word-wrap: break-word;">[4,5,6]</td></tr>
<tr><td style="word-wrap: break-word;">unique_id</td><td>False</td><td style="word-wrap: break-word;">UNIQUE_ID (hidden)</td><td style="word-wrap: break-word;">Internal identifier for logging/trace. Not user-editable.</td><td style="word-wrap: break-word;">auto-assigned</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">ANY (WILDCARD)</td><td style="word-wrap: break-word;">The processed value from Passthrough or Text, converted according to output_type.</td><td style="word-wrap: break-word;">3.14</td></tr>
</tbody>
</table>
</div>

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
