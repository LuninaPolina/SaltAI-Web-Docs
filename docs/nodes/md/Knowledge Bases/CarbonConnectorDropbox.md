# Dropbox

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves and returns the contents of selected Dropbox files that have been indexed in the Carbon service. It aggregates the fetched file contents into a single string, each wrapped with lightweight file tags, and supports an optional query to narrow the returned content.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorDropbox.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to pull text content from Dropbox files (already connected/indexed in Carbon) for downstream processing, such as prompting LLMs or building context for RAG. Provide the targeted file IDs via the Carbon file picker, and optionally add a query to filter the returned chunks.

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
<tr><td style="word-wrap: break-word;">file_ids</td><td>True</td><td style="word-wrap: break-word;">CARBON_FILE_IDS</td><td style="word-wrap: break-word;">The set of Dropbox file identifiers to fetch from Carbon. Typically supplied by a Carbon file selector tied to the Dropbox integration.</td><td style="word-wrap: break-word;">[101, 205, 309]</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Injected user identifier to authorize and scope the file query. This is auto-populated by the system.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional text query to filter the returned files or chunks (e.g., limit to sections containing certain keywords).</td><td style="word-wrap: break-word;">error budget policy</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A single aggregated string containing the fetched file contents. Each file (or chunk) is wrapped in simple tags to delineate boundaries.</td><td style="word-wrap: break-word;"><file id="101">\n...content...\n</file>\n<file id="205-chunk:0">\n...content...\n</file></td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Integration targeting**: This node is locked to the Dropbox integration; ensure your files come from the Dropbox connector in Carbon.
- **File selection source**: file_ids should come from the Carbon file picker for Dropbox. They are passed as a serialized list of IDs.
- **User context**: salt_user_id is auto-injected and must be present; it scopes access to the user’s authorized files.
- **Optional filtering**: The query input can reduce the volume of returned content by matching relevant sections.
- **Output format**: Output is a single STRING with each file (and optional chunk) wrapped in tags like <file id="..."> ... </file>.
- **Service dependency**: Requires connectivity to the Carbon Files service endpoint; requests are subject to network timeouts and service availability.

## Troubleshooting
- **JSON decode error for file_ids**: Ensure file_ids is a valid serialized list (e.g., [101, 205]); reselect files via the Carbon file picker if necessary.
- **Empty or missing output**: Confirm the selected Dropbox files exist and are indexed; try removing or changing the query filter to broaden results.
- **Authorization or access issues**: Verify the user is connected to Dropbox in Carbon and has permissions to the selected files; ensure salt_user_id is correctly injected.
- **Service request failed/timeouts**: Check network connectivity to the Carbon service and retry; large selections may need narrowing via query or fewer file_ids.
- **Unexpected tags or formatting**: The output is intentionally wrapped in file tags for downstream parsing; strip or parse as needed in subsequent nodes.
