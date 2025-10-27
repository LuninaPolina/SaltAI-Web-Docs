# Text

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Provides a user-editable text field for workflows. Supports single-line and multi-line input and passes the entered text downstream for further processing. Also surfaces the entered text in the UI so it can be viewed during runs.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/SaltTextInput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to enter prompts, parameters, or any free-form text that other nodes in the workflow will consume. Common in prompt-driven pipelines, configuration text entry, or as a simple text source for testing downstream logic.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| input| True| STRING | The text to pass through the workflow. Accepts single-line or multi-line content. | Write a 2-sentence summary of the following topic: renewable energy. |
| unique_id| False| UNIQUE_ID | Hidden system field used to track the node instance for UI updates. Not user-editable. | 123456789 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| output| WILDCARD | The text provided by the user. Can be connected to nodes that accept text or general-purpose inputs. | The quick brown fox jumps over the lazy dog. |

## Important Notes
- Supports multi-line entry; newlines are preserved.
- If no text is provided, an empty string is emitted.
- Output type is wildcard for flexible connections, but downstream nodes must still be able to handle string content.
- The node also updates the UI with the entered text so it can be viewed in run/output panels.

## Troubleshooting
- Entered nothing and downstream node failed: Provide a non-empty string or add validation upstream.
- Downstream node rejects the connection: Ensure the receiving node accepts string input, even though this node advertises a wildcard output.
- Line breaks not appearing as expected in the consumer: Verify the downstream node preserves or interprets newline characters correctly.
