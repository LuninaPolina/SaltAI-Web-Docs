# RxNorm Drugs by Class

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves the list of RxNorm drug members associated with a specified drug class. You provide an RxClass class identifier and a relationship source (e.g., ATC, RXNORM), and the node returns a JSON string of the matched drug members plus a status message.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxClassDrugMembers.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need all RxNorm drugs that belong to a given class from a specific classification or source system. Typical workflow: first identify or select a class (e.g., via an RxClass search or class info node), then pass the class_id here along with the desired relationship_source (e.g., ATC) to obtain the member drugs for downstream analysis, filtering, or display.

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
<tr><td style="word-wrap: break-word;">class_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The RxClass class identifier to query (e.g., ATC code, MEDRT, etc.). Must not be empty.</td><td style="word-wrap: break-word;">D007398</td></tr>
<tr><td style="word-wrap: break-word;">relationship_source</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Source system to use for the class-to-drug relationship mapping. Determines which relationship set is queried.</td><td style="word-wrap: break-word;">ATC</td></tr>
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
<tr><td style="word-wrap: break-word;">drug_members</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON string containing the request context and the returned drug members for the given class and relationship source.</td><td style="word-wrap: break-word;">{"class_id": "D007398", "relationship_source": "ATC", "drug_members": {"drugMemberGroup": {"drugMember": [...]}}}</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message indicating success or describing any error encountered.</td><td style="word-wrap: break-word;">Successfully retrieved drug members for class ID D007398 with relationship source ATC</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Relationship source options: ATC, ATCPROD, CDC, DAILYMED, FDASPL, FMTSME, MEDRT, RXNORM, SNOMEDCT, VA. Choose the one matching your classification context.
- class_id must be a valid RxClass identifier for the chosen relationship source. An empty or invalid ID will return an error status.
- All outputs are strings; the primary result is a JSON string. Parse it before further programmatic use.
- Returned payload structure mirrors the upstream RxClass service response. Some classes may return no members depending on the source.
- Large classes may produce large JSON results; consider downstream filtering if needed.

## Troubleshooting
- Error: Class ID cannot be empty: Ensure class_id is provided and non-blank.
- API Error in status: Indicates an upstream service issue or invalid parameters. Verify class_id and relationship_source and retry.
- Empty or missing drug members: The selected relationship_source may not map drugs for this class. Try a different source (e.g., RXNORM or ATC).
- Unexpected output format: The node returns a JSON string; ensure you parse the string before accessing fields.
