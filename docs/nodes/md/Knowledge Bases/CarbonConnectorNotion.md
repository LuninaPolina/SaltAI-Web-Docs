# Notion

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches content from Notion via the Carbon service using selected file IDs. It optionally applies a query to narrow which files or chunks are returned. The node outputs a single concatenated string where each returned file/chunk is wrapped in a simple <file> tag.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorNotion.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to bring Notion documents into your workflow. Select or pass the Notion file IDs (from the Carbon integration picker), optionally provide a query to filter down relevant content, and the node will return a single string containing the matched files/chunks. Commonly used ahead of LLM prompting or text processing nodes that expect combined source text.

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
<tr><td style="word-wrap: break-word;">file_ids</td><td>True</td><td style="word-wrap: break-word;">CARBON_FILE_IDS</td><td style="word-wrap: break-word;">IDs of Notion files to fetch, provided by the Carbon integration picker scoped to Notion.</td><td style="word-wrap: break-word;">["12345", "67890"]</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Injected by the backend; identifies the current Salt user for authorization with the Carbon service.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional filter string to narrow which files/chunks are returned by the Carbon service.</td><td style="word-wrap: break-word;">meeting notes after:2024-01-01</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A single concatenated string of all returned files/chunks, each wrapped as <file id="...">content</file>.</td><td style="word-wrap: break-word;"><file id="12345"> Document content... </file> <file id="67890-chunk:2"> Chunked content... </file></td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Integration scope**: This node is specifically scoped to Notion. The file picker will only show Notion-synced items.
- **Output format**: The node returns a single STRING where each item is wrapped in <file id="..."> tags; downstream nodes should parse accordingly.
- **Query is optional**: Leave blank to fetch all selected items; add a query to reduce or refine results.
- **Authorization**: The hidden salt_user_id is required and is injected by the backend; do not modify.
- **Service dependency**: Requires the Carbon service to be reachable and properly configured with Notion data indexed.
- **Timeouts**: Requests use a default timeout; large queries or many files may increase response time.

## Troubleshooting
- **Invalid JSON in file_ids**: If you see a JSON decode error, ensure file_ids resolves to a valid JSON array (e.g., ["12345", "67890"]).
- **Empty output**: Check that the selected files are valid and that the query is not overly restrictive.
- **Request failed**: Network or service issues can cause failures. Verify Carbon endpoint configuration and connectivity, then retry.
- **Permission issues**: If files are not returned as expected, confirm the salt_user_id has access to the specified Notion items in Carbon.
- **Unexpected output format**: Remember the output is a single string with multiple <file> blocks; split or parse before structured processing if needed.
