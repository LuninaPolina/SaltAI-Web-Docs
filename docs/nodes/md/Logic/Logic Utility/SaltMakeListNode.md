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
<tr><td style="word-wrap: break-word;">value1</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">First value to include in the list. Must be connected.</td><td style="word-wrap: break-word;">42</td></tr>
<tr><td style="word-wrap: break-word;">value2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">alpha</td></tr>
<tr><td style="word-wrap: break-word;">value3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">3.14</td></tr>
<tr><td style="word-wrap: break-word;">value4</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">value5</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">{'key': 'value'}</td></tr>
<tr><td style="word-wrap: break-word;">value6</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">[1, 2, 3]</td></tr>
<tr><td style="word-wrap: break-word;">value7</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">beta</td></tr>
<tr><td style="word-wrap: break-word;">value8</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;"></td></tr>
<tr><td style="word-wrap: break-word;">value9</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional additional value to include in the list.</td><td style="word-wrap: break-word;">gamma</td></tr>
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
<tr><td style="word-wrap: break-word;">list</td><td style="word-wrap: break-word;">WILDCARD (as list)</td><td style="word-wrap: break-word;">A list containing all connected input values in order (value1, value2, ..., value9).</td><td style="word-wrap: break-word;">['alpha', 'beta', 'gamma']</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Only connected inputs are included in the output list; unconnected sockets are skipped.
- Inputs accept any type (WILDCARD), and mixed types in the resulting list are supported.
- The maximum number of inputs available is value1 through value9 (9 total).
- Output is a single list; downstream nodes expecting a list should connect to this output.

## Troubleshooting
- If the output list is empty, ensure value1 is connected; it is required.
- If an expected item is missing from the list, confirm that the corresponding value socket is connected.
- If downstream nodes reject the output, verify they accept lists and can handle mixed-value types.
