# Accumulation Head

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Extracts the first element (head) from an ACCUMULATION. If the accumulation is empty or invalid, it returns None. The output type matches whatever type the first element is (wildcard).

</div>
<div style="flex: 0 0 300px;"><img src="../../../../../images/previews/Logic/Flow Control/Accumulation/SaltAccumulationHeadNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after building an ACCUMULATION (e.g., with Accumulate or List to Accumulation) when you need just the first item. Common in list-processing flows to peek at the head element for conditional logic or as a simple selector.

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
<tr><td style="word-wrap: break-word;">accumulation</td><td>True</td><td style="word-wrap: break-word;">ACCUMULATION</td><td style="word-wrap: break-word;">An accumulation object representing a list-like container produced by compatible nodes. Must be a valid ACCUMULATION (internally a dict with an 'accum' list).</td><td style="word-wrap: break-word;">{'accum': [42, 7, 9]}</td></tr>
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
<tr><td style="word-wrap: break-word;">head</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The first element of the accumulation. If the accumulation is empty or invalid, returns None.</td><td style="word-wrap: break-word;">42</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Valid ACCUMULATION required**: Passing a plain list or other types will result in None; use Accumulate or List to Accumulation to construct a proper ACCUMULATION.
- **Empty-safe**: Returns None when the accumulation has no elements.
- **Type passthrough**: The output type matches the type of the first element (could be number, string, image, etc.).
- **Non-mutating**: Does not modify the input accumulation.

## Troubleshooting
- **Output is None unexpectedly**: Ensure the input is a valid ACCUMULATION (e.g., from Accumulate or List to Accumulation), not a raw list or other structure.
- **Empty accumulation**: If the source accumulation has no items, the node will return None by design. Populate items first (e.g., via Accumulate).
- **Type mismatch downstream**: Because the output is WILDCARD, confirm downstream nodes accept the specific type produced by the head element.
