# Google Drive

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Connects to your Google Drive via Salt's Carbon data platform and fetches the contents of selected files. It returns a single combined text output, with each file’s content wrapped in simple XML-like tags and optionally filtered by a query.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorGoogleDrive.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to bring documents from Google Drive into your workflow for analysis, retrieval-augmented generation, or downstream processing. First, ensure your Google Drive account is connected through the Carbon connection modal and select files with the Carbon file picker. Optionally provide a query to narrow the returned content (e.g., match certain keywords). The node outputs one text block that aggregates all selected files’ content, ready for prompt injection or further processing.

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
<tr><td style="word-wrap: break-word;">file_ids</td><td>True</td><td style="word-wrap: break-word;">CARBON_FILE_IDS</td><td style="word-wrap: break-word;">Identifiers for Google Drive files selected through the Carbon file picker. Must correspond to files accessible via your connected Google Drive integration.</td><td style="word-wrap: break-word;">["1a2b3c", "9z8y7x"]</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Automatically provided user identifier for authorization. You generally don’t set this manually.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional text filter to narrow down which file chunks or sections are returned (e.g., keywords). Leave empty to return all content from the selected files.</td><td style="word-wrap: break-word;">project roadmap OR Q4 milestones</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A single aggregated string containing the matched file contents. Each file’s content is wrapped as <file id="...">...content...</file> for clarity.</td><td style="word-wrap: break-word;"><file id="1a2b3c">\n...file content...\n</file>\n<file id="9z8y7x">\n...more content...\n</file></td></tr>
</tbody>
</table>
</div>

## Important Notes
- You must have an active Google Drive connection established in Carbon before using this node.
- file_ids should come from the Carbon file picker; do not handcraft them unless you know the exact expected format.
- The optional query filters the returned content; if too restrictive, results may be empty.
- Output is a single string, not a list. If you need per-file handling, split on the <file ...> markers downstream.
- Access permissions in Google Drive and Carbon govern what can be fetched; ensure the connected account has access to the selected files.

## Troubleshooting
- If no content is returned, verify that your Google Drive connection is active and that the selected files are still accessible.
- If results are unexpectedly empty, clear or relax the query input to include more content.
- If you see errors about file_ids, ensure they’re valid IDs from the Carbon file picker and formatted as a JSON array string (e.g., ["id1","id2"]).
- Authentication or authorization errors typically indicate an expired or missing Carbon connection; reconnect Google Drive through the Carbon connection modal and try again.
- Slow or timeout issues may be caused by very large files or many selections; reduce the number of files or refine the query to limit content.
