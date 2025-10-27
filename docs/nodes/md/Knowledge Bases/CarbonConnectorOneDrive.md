# OneDrive

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches text content for selected OneDrive files connected via Carbon. It queries the Carbon Files service with the chosen file IDs and returns a single concatenated string where each file's content is wrapped in lightweight <file> tags.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorOneDrive.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after you have connected a OneDrive account through the Carbon connect flow and selected files. Pass the provided file_ids into this node to retrieve their contents for use in downstream tasks such as prompting LLMs, summarization, or search. Optionally include a query to narrow the returned content (e.g., keyword filter).

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| file_ids| True| CARBON_FILE_IDS | A JSON-encoded array of Carbon file IDs from the OneDrive integration. Provided by the file picker/Carbon Connect flow. | [12345, 67890] |
| salt_user_id| True| HIDDEN | Injected by the system; identifies the authenticated Salt user making the request. | SALTAI_USER_ID |
| query| False| STRING | Optional text filter to narrow the content returned from the selected files. | quarterly financial summary |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | A single concatenated string of the fetched file contents. Each file is wrapped as <file id="...">content</file>, and may include a chunk tag if applicable. | <file id="12345">\nDocument text...\n</file>\n<file id="67890-chunk:0">\nAnother text chunk...\n</file> |

## Important Notes
- File selection must come from the OneDrive integration in Carbon; ensure the OneDrive account is connected and files are authorized.
- file_ids must be a valid JSON string (array of IDs). Invalid JSON will cause the node to fail.
- The node returns a single STRING output with all results concatenated; plan downstream parsing accordingly.
- The optional query is applied server-side to help filter content returned.
- salt_user_id is managed by the system and should not be manually altered.

## Troubleshooting
- Error decoding JSON file_ids: Ensure file_ids is a valid JSON array string (e.g., [123, 456] or ["123", "456"]).
- Request failed to Carbon: Check network connectivity, Carbon service availability, and that your user is authenticated.
- Empty or missing results: Confirm the selected file IDs are valid, accessible, and match the OneDrive integration; adjust the query if it filters out content.
- Permission issues: Reconnect OneDrive in the Carbon connect modal and grant required permissions; reselect files.
