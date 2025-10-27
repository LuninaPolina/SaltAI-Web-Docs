# S3

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a Carbon data connector targeting Amazon S3. This node declares that downstream Carbon-powered nodes should use the S3 integration, enabling retrieval and processing of files stored in S3 via your organization’s Carbon connection.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorS3.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when your workflow needs to access content from Amazon S3 through Carbon. Typically, you place it early in a data or RAG workflow to define the source system. Downstream Carbon nodes (e.g., search/index/query) will use the integration specified here to find and work with S3 files the user/org has connected in Carbon.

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
<tr><td style="word-wrap: break-word;">Not specified</td><td>False</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">This node inherits its interface from the Carbon data node base. Specific configurable fields (if any) are not provided in the available source.</td><td style="word-wrap: break-word;">Not specified</td></tr>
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
<tr><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Provides a Carbon integration context bound to Amazon S3 for downstream Carbon file discovery/query nodes.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node requires an existing, authorized Carbon connection to Amazon S3 for the user/org.
- Make sure the intended S3 buckets, paths, and permissions are configured in Carbon; the node itself does not grant or modify AWS permissions.
- Display name is shown as “S3” in the canvas.
- Place this node before Carbon file/query/search or ingestion nodes so they inherit the correct integration context.

## Troubleshooting
- If you see no files, ensure your Carbon S3 connection is set up and authorized for the correct buckets and prefixes.
- If permission errors occur, verify AWS IAM permissions for the connected credentials in Carbon.
- If the node appears but downstream nodes cannot find content, confirm that those nodes are configured to use the provided Carbon integration context.
- If the Carbon modal or connection flow doesn’t appear in your UI, ensure your environment is configured to obtain a Carbon access token and that Carbon services are reachable.
