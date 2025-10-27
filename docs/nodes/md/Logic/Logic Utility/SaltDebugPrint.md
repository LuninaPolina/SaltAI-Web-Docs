# SaltDebugPrint

A debug utility node that logs a readable representation of an input value and its type to the console (logger) while passing the value through unchanged. It supports nested Python containers and Torch tensors, showing tensors by their shape.

<img src="../../../../images/previews/Logic/Logic Utility/SaltDebugPrint.png" alt="Preview" style="max-width: 800px; width: 100%;" />

## Usage

Insert this node at points in your workflow where you need to inspect intermediate values without altering data flow. Provide a label to identify the log line, and connect the output forward to continue processing.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| value| True| WILDCARD | Any value to inspect. Lists, tuples, dicts are traversed; Torch tensors are shown by shape. | [1, 2, 3] or {'a': 1} or Tensor(shape=[1, 3, 256, 256]) |
| label| True| STRING | Label used to prefix the debug message, helping you identify the source of the log line. | encoder_output_check |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The original input value, passed through unchanged so it can be used inline in the workflow. | Same as input 'value' |

## Important Notes
- This node logs at debug level; ensure your logger is configured to show DEBUG messages to see output.
- Complex/nested data structures are converted to a compact string representation; Torch tensors are displayed as Tensor[shape] rather than full contents.
- For very large lists/tuples/dicts, building the debug string may be slow; consider limiting size before printing.
- Although the tooltip mentions an optional label, the label input is required by the node and must be provided.
- The node does not modify the value; it is strictly pass-through after logging.

## Troubleshooting
- No output appears: Ensure the logging level is set to DEBUG and that logs are visible in your environment.
- Performance slows when connected: You may be logging very large nested structures; reduce data size or avoid printing in tight loops.
- Tensor values not shown in full: This is expected; only the tensor's shape is printed. Convert to a smaller sample or stats if you need content.
- Label collisions make logs hard to follow: Use unique, descriptive labels at each debug point.
