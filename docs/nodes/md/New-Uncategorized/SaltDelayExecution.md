# Delay Execution

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Pauses workflow execution for a specified number of seconds, then forwards the provided input unchanged. Supports fractional seconds for sub-second delays and passes through any data type without modification.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltDelayExecution.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to introduce a timed pause in your pipeline, for example to rate-limit requests, wait for external resources, or stage concurrent operations. Place it inline before nodes that should receive the delayed data; it will block until the delay elapses and then pass the input onward.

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
<tr><td style="word-wrap: break-word;">delay</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Length of time to wait in seconds. Accepts fractional values (e.g., 0.5 for half a second).</td><td style="word-wrap: break-word;">2.5</td></tr>
<tr><td style="word-wrap: break-word;">input</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Optional data to pass through after the delay. Any type is accepted and forwarded unchanged.</td><td style="word-wrap: break-word;">Any data (e.g., an image object, text, metadata dict)</td></tr>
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
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The same data received on the input, forwarded after the delay completes.</td><td style="word-wrap: break-word;">Same value as provided to input (or null/None if no input was provided)</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node blocks during the delay; downstream execution will not proceed until the delay completes.
- Timing is best-effort and may be slightly longer than requested depending on system scheduling.
- If no input is connected, the node outputs a null/None value, which may not be accepted by some downstream nodes.
- Supports sub-second delays by using fractional values (e.g., 0.001 ≈ 1 ms).
- Does not transform or validate the input type; it simply forwards it unchanged after waiting.

## Troubleshooting
- Workflow appears to hang: Verify the delay value isn’t set too high and that the node is intentionally blocking at that point.
- Downstream node errors about type or missing data: Ensure you supplied an input; otherwise this node outputs null/None.
- Delay not precise enough: Minor deviations are normal due to system scheduling; avoid relying on exact millisecond precision.
- High overall runtime: Reduce the delay value or remove the node where delays are not strictly necessary.
