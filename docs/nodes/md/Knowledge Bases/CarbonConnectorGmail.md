# Gmail

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Establishes a Carbon data connection targeting the Gmail integration. This node identifies Gmail as the source system and delegates the actual data access, authentication, and retrieval behavior to the shared Carbon data node logic.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorGmail.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to connect your workflow to Gmail data via Carbon (for example, to make messages or attachments available to downstream processing nodes). Typically, you first connect the Gmail account through the Carbon connection flow, then place this node in workflows that read from Carbon-managed sources.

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
<tr><td style="word-wrap: break-word;">Not specified</td><td>False</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">This node inherits its configuration from the base Carbon data node. Any required fields (such as connection, scope, or filters) are defined by the underlying Carbon data node behavior.</td><td style="word-wrap: break-word;">Not specified</td></tr>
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
<tr><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Provides a reference or handle to Gmail-sourced data managed by Carbon for use by subsequent nodes.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node only selects the Gmail integration; all core behavior (inputs, outputs, and processing) is provided by the underlying Carbon data node.
- A valid Gmail connection must be established in Carbon before this node can access any data.
- Permissions and access scopes for Gmail are governed by the Carbon integration; ensure the connected account has appropriate access.

## Troubleshooting
- Gmail data not appearing: Confirm that the Gmail account is connected in Carbon and that permissions/scopes were granted.
- Authentication errors: Reconnect the Gmail integration in Carbon to refresh tokens and verify access.
- Downstream node fails to read data: Ensure the workflow includes compatible nodes that can consume Carbon-managed data from a Gmail source.
