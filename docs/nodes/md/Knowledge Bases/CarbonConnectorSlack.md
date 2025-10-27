# Slack

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves text content from files indexed via the Slack integration and returns them as a single concatenated string. Each file (or chunk) is wrapped in a lightweight <file id="..."> block to preserve source identity.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorSlack.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to pull Slack messages or file content (previously indexed in Carbon) into your workflow for prompting, grounding, or analysis. Typically placed early in a pipeline to fetch relevant context from Slack channels or threads before passing the combined text to downstream processing nodes.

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
<tr><td style="word-wrap: break-word;">file_ids</td><td>True</td><td style="word-wrap: break-word;">CARBON_FILE_IDS</td><td style="word-wrap: break-word;">Select one or more Slack-sourced files or chunks from your Carbon index. This selector is scoped to Slack and returns the chosen IDs.</td><td style="word-wrap: break-word;">[12345, 67890]</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Injected automatically; identifies the current Salt user for permissions and data scoping. Not user-editable.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional text filter to further narrow what content is returned from the selected Slack files or chunks.</td><td style="word-wrap: break-word;">incident report status update</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A single string containing all returned Slack content, with each item wrapped in <file id="..."> blocks. Useful for direct ingestion into LLM prompts or text-processing nodes.</td><td style="word-wrap: break-word;"><file id="12345">\nMessage content from Slack...\n</file>\n<file id="67890-chunk:2">\nThread snippet...\n</file></td></tr>
</tbody>
</table>
</div>

## Important Notes
- The file_ids input must be a valid JSON array of IDs. If you are binding this programmatically, ensure it is a JSON string like [123, 456].
- This node is restricted to the Slack integration and only lists Slack-indexed items in the file selector.
- Results are concatenated into a single string. If you need per-file handling, split the output by <file id= markers downstream.
- Each returned block may include a chunk suffix in its id (e.g., 67890-chunk:2) when content is chunked.
- The salt_user_id is provided by the platform to enforce access control; using another user's ID is not supported.

## Troubleshooting
- Invalid file_ids format: Ensure file_ids is a JSON array string (e.g., [123, 456]).
- No results returned: Confirm the selected Slack files exist, the query isn't overly restrictive, and you have access to the content.
- Permission issues: Verify your account has access to the selected Slack sources within Carbon.
- Network or service errors: Retry later and confirm the Carbon service is reachable. If failures persist, check system logs for request or response parsing errors.
- Unexpected concatenated output structure: Downstream nodes expecting separate items should parse the <file id="..."> blocks or adjust pipeline design.
