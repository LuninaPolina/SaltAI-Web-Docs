# Documents

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches document content from the user's local files via the Carbon data service. You provide selected file identifiers and an optional query filter, and the node returns a single combined text output with each file's content wrapped for easy downstream processing.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorLocalFiles.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to retrieve text from locally stored documents that have been indexed/linked to your Salt account. Typical workflow: select files (producing file IDs for the Local Files integration), optionally provide a query to narrow returned content, then feed the combined output into analysis, summarization, or question-answering nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| file_ids| True| CARBON_FILE_IDS | A JSON-encoded list of file IDs associated with the Local Files integration. These IDs identify which documents to fetch. | ["file_12345", "file_67890"] |
| salt_user_id| True| HIDDEN | Injected by the platform; ties the request to the authenticated Salt user. Do not modify. | SALTAI_USER_ID |
| query| False| STRING | Optional search/filter query to narrow which parts of the selected files are returned. | project roadmap AND Q3 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | A single combined string containing the requested file contents. Each file or chunk is wrapped with a <file id="...">...</file> marker to preserve source context. | <file id="12345">\nDocument content here...\n</file>\n<file id="67890-chunk:2">\nMore content...\n</file> |

## Important Notes
- File IDs must be a valid JSON array string; invalid JSON will cause an error.
- This node targets the Local Files integration specifically; ensure the provided IDs belong to Local Files.
- The platform injects the salt_user_id automatically; it identifies the requesting user for authorization.
- Network availability of the Carbon data service is required; requests may time out after approximately 30 seconds.
- The output is a single concatenated string with per-file (and possibly per-chunk) wrappers; downstream nodes should parse accordingly if needed.

## Troubleshooting
- JSON decoding error for file_ids: Ensure file_ids is a valid JSON array string (e.g., ["file_1", "file_2"]).
- Request failed or timed out: Check network connectivity and that the Carbon service is reachable; retry or reduce the number of files.
- Empty or missing results: Verify the file IDs exist and are accessible to the current user; remove overly restrictive query filters.
- Unexpected content structure: The output includes <file id="..."> wrappers and may include chunk suffixes; adjust downstream parsing to handle these markers.
- Unauthorized or access denied: Confirm the user has permission to access the specified files under the Local Files integration.
