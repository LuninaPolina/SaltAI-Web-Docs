# Google Cloud Storage

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Provides a Carbon data connector targeting Google Cloud Storage. It inherits all behavior from the Carbon data connector base and selects the GCS integration, enabling workflows to link to and operate on content stored in GCS.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorGCS.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to connect your SaltAI workflow to Google Cloud Storage as a data source through Carbon integrations. Typical use is to authenticate with Carbon, select the GCS integration, and then use downstream nodes to query, sync, or process files referenced from the connected bucket(s).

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
<tr><td style="word-wrap: break-word;">Not specified</td><td>False</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">This node relies on the common inputs defined by the base Carbon data connector. Specific fields (such as authentication or resource selection) are inherited and not defined in this node.</td><td style="word-wrap: break-word;">Not specified</td></tr>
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
<tr><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Outputs follow the base Carbon data connector conventions (e.g., a reference to the configured data source or connection). This node itself does not define custom outputs.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node selects the Google Cloud Storage integration; all other behavior (including inputs and outputs) is inherited from the base Carbon data connector.
- Proper authorization and permissions to the target GCS bucket(s) are required in your Carbon integration setup.
- A valid Carbon environment and user-scoped token may be required for operations that access or sync data.

## Troubleshooting
- Authentication or permission errors: Verify your Carbon token is valid and the GCS integration has the necessary IAM permissions for the target bucket(s).
- Resource not found: Confirm the bucket name and object paths are correct and accessible to the configured integration.
- No data flowing downstream: Ensure downstream nodes are compatible with the base Carbon connector’s output and that required base inputs are provided.
