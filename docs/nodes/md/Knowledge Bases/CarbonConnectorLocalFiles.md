# Documents

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Connects to the Carbon data platform using the Local Files integration. This node delegates all behavior to a common Carbon data node base, targeting the LOCAL_FILES source to access or work with documents stored on the local filesystem.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorLocalFiles.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want to connect your workflow to documents located on local storage via the Carbon service. It is typically placed early in a data pipeline to make local documents available for downstream processing, search, or analysis nodes that interact with Carbon-managed data.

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
<tr><td style="word-wrap: break-word;">Not specified</td><td>False</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Inputs are defined by the shared Carbon data node base. They may include user/context identifiers, query or filter parameters, and connection options for the Carbon service.</td><td style="word-wrap: break-word;">Not specified</td></tr>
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
<tr><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Outputs are defined by the shared Carbon data node base. They typically represent documents or query results made available from the Local Files integration.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node is a thin wrapper that selects the Local Files integration; its inputs and outputs are determined by the common Carbon data node base.
- Requires a properly configured Carbon service and appropriate authentication/authorization to access local documents.
- The display name for this node is Documents, which maps to the Local Files integration in Carbon.

## Troubleshooting
- If no data is returned, verify the Carbon service is reachable and that the Local Files integration is configured for the target environment.
- If authentication errors occur, ensure that a valid token or user context is provided according to your Carbon service setup.
- If downstream nodes fail to parse outputs, confirm their expected input types match the outputs produced by the Carbon data node base.
