# Notion Writer

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a new Notion page from Markdown content. You provide a Notion integration token, a parent (database or page), a title, and Markdown content; the node converts the Markdown to Notion blocks and creates the page. Returns a success/error status and a JSON-formatted response string with either the created page URL or error details.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Outputs/Writers/Notion Writer.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of a workflow when you want to publish generated text as a formatted Notion page. Typical flow: generate or assemble Markdown content upstream (including headings, bold/italic, code, links), then pass it here with a valid Notion token, the target parent (database or page) ID, and an optional cover image URL.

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
<tr><td style="word-wrap: break-word;">token</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Notion API integration token with access to the specified parent (database or page).</td><td style="word-wrap: break-word;">secret_abc123...</td></tr>
<tr><td style="word-wrap: break-word;">parent_type</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Type of the parent in which to create the page. Must match the actual parent referenced by parent_id.</td><td style="word-wrap: break-word;">database (options: database, page)</td></tr>
<tr><td style="word-wrap: break-word;">parent_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The ID of the parent Notion object (database ID or page ID) where the new page will be created.</td><td style="word-wrap: break-word;">b5c3f7a8e0a14abdaa1234567890abcd</td></tr>
<tr><td style="word-wrap: break-word;">title</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Title of the new Notion page.</td><td style="word-wrap: break-word;">Weekly Research Summary</td></tr>
<tr><td style="word-wrap: break-word;">content</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Markdown content for the page body. Supports common Markdown (headings, bold, italic, code, links) which will be converted to Notion blocks.</td><td style="word-wrap: break-word;"># Overview This week we explored...  - Finding A - Finding B</td></tr>
<tr><td style="word-wrap: break-word;">cover_url</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional URL of a cover image for the page.</td><td style="word-wrap: break-word;">https://example.com/cover.jpg</td></tr>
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
<tr><td style="word-wrap: break-word;">Status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Operation result: 'Success' or 'Error'.</td><td style="word-wrap: break-word;">Success</td></tr>
<tr><td style="word-wrap: break-word;">Response</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON-formatted string. On success: {"url": "<created_page_url>"}. On error: {"error": "<message>"}.</td><td style="word-wrap: break-word;">{"url": "https://www.notion.so/workspace/Page-Title-abcdef1234567890"}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Output node**: This is designed as an output node to finalize and publish content to Notion.
- **Parent match**: Ensure parent_type (database or page) matches the actual parent_id you provide.
- **Permissions**: The provided token must have access to the parent and permission to create pages.
- **Content format**: Input content is treated as Markdown and converted to Notion blocks; some advanced Markdown/LaTeX may have limitations.
- **Response format**: The Response output is a JSON string, not an object; parse it if you need to use fields downstream.
- **Dependencies**: Requires notion-client. The Markdown conversion relies on the md2notion module bundled with this node.

## Troubleshooting
- **Authentication failed (invalid token or no access)**: Verify the token is correct, belongs to the intended integration, and the integration has been shared with the target database or page.
- **Invalid parent_id or mismatched parent_type**: Confirm the ID is correct and that parent_type matches the object type (database vs page).
- **Missing dependency (notion-client)**: Install notion-client (version 2.2.1) in the environment and restart.
- **Unexpected error in Response**: The Response will contain {"error": "..."}. Review the message (e.g., rate limits, invalid properties) and adjust inputs accordingly.
- **Unsupported Markdown or formatting issues**: Simplify the Markdown or adjust content formatting if certain constructs don’t render as expected in Notion.
- **Cover image not applied**: Ensure cover_url is a reachable, publicly accessible URL and that Notion allows setting covers for the target parent type.
