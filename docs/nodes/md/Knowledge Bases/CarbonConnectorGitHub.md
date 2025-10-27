# GitHub

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Connects to the Carbon service to retrieve the text content of files previously ingested from GitHub. It returns a single combined string where each file’s content is wrapped in a simple <file id="..."> block. Supports an optional query to further narrow which file chunks or sections are returned by the Carbon service.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorGitHub.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to bring GitHub-sourced content (e.g., repository files or chunks ingested into Carbon) into your workflow for prompting, analysis, or downstream processing. Typically, you select file IDs via the platform’s file picker for the GitHub integration, optionally provide a query to filter content, and then pass the combined output string to other nodes.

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
<tr><td style="word-wrap: break-word;">file_ids</td><td>True</td><td style="word-wrap: break-word;">CARBON_FILE_IDS</td><td style="word-wrap: break-word;">A JSON-encoded list of file IDs associated with the GitHub integration. These IDs reference files/chunks that were ingested into Carbon from GitHub.</td><td style="word-wrap: break-word;">[12345, 67890]</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Injected by the platform. Identifies the current Salt user for authorization and access checks in the Carbon service.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional filter to narrow the returned content (e.g., search terms to limit which parts of the files are returned). Leave empty to return all matching content for the selected file IDs.</td><td style="word-wrap: break-word;">README OR license</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A single concatenated string of the retrieved content. Each file/chunk is wrapped in a <file id="...">...</file> block.</td><td style="word-wrap: break-word;"><file id="12345"> ...file content... </file> <file id="67890"> ...file content... </file></td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node specifically targets the GitHub integration; ensure your selected file IDs belong to GitHub-ingested content.
- file_ids must be valid JSON (e.g., a JSON array). If it is not, the node will fail.
- salt_user_id is provided automatically by the platform and should not be altered.
- The optional query is passed to the Carbon service to refine results; leave blank to retrieve all content from the specified file IDs.
- The output is a single string, suitable for passing into LLM or text-processing nodes; it wraps each returned file/chunk with <file id="..."> tags.

## Troubleshooting
- Error decoding JSON file_ids: Ensure file_ids is a valid JSON array string (e.g., [123, 456] or ["123", "456"]).
- Empty or partial results: Verify the selected file IDs exist and belong to the GitHub integration, and adjust the query to be less restrictive.
- Access or permission issues: Confirm the current user has access to the requested files in Carbon (salt_user_id must correspond to the correct user).
- Request timeout or failure: Try again later or reduce the scope (fewer file IDs); network or service availability can affect requests.
- Unexpected output formatting: Downstream nodes should handle the <file id="..."> wrapper. If needed, strip tags or parse the blocks before further processing.
