# RxClass Members

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves the member drugs of a specified RxClass from the RxClass (RxNav) API. Returns the full JSON of class members and also extracts two convenience lists: the RxCUI identifiers and the drug names for each member. Handles empty inputs and API errors with clear status messages.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxClassMembers.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have an RxClass identifier and want to list all drug members belonging to that class. Typical workflow: first search or look up a class (e.g., via RxClass Search or RxClass Information), then pass the class_id and choose the classification system (relaSource) to retrieve its members. The resulting RxCUIs and names can be fed into downstream nodes (e.g., RxTerms info or further RxNorm lookups).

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
<tr><td style="word-wrap: break-word;">class_id</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The RxClass identifier for the class whose members you want to retrieve. This ID comes from RxClass and depends on the classification system/source.</td><td style="word-wrap: break-word;">100</td></tr>
<tr><td style="word-wrap: break-word;">class_system</td><td>True</td><td style="word-wrap: break-word;">SELECT</td><td style="word-wrap: break-word;">The classification source (relaSource) to use when fetching class members. Options are dynamically fetched from RxClass (e.g., ATC, MEDRT, VA, SNOMEDCT, etc.).</td><td style="word-wrap: break-word;">ATC</td></tr>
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
<tr><td style="word-wrap: break-word;">class_members</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string containing the full API response for the class members, wrapped with the provided class_id.</td><td style="word-wrap: break-word;">{"class_id": "100", "data": {"drugMemberGroup": {"drugMember": [...]}}}</td></tr>
<tr><td style="word-wrap: break-word;">members_rxcui</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array of the RxCUI values extracted from each member's minConcept.</td><td style="word-wrap: break-word;">["83367", "617314"]</td></tr>
<tr><td style="word-wrap: break-word;">members_name</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON array of the member drug names extracted from each member's minConcept.</td><td style="word-wrap: break-word;">["Lisinopril", "Enalapril"]</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message indicating success or the error encountered.</td><td style="word-wrap: break-word;">Successfully retrieved RxClass members for class ID 100</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Ensure class_id is valid for the selected class_system (relaSource); mismatches can yield empty results.
- The list of selectable class_system values is fetched from the RxClass API; if that fetch fails, options may be incomplete or empty.
- On error: class_members returns "{}", members_rxcui and members_name return "[]", and status contains the error message.
- Large classes may return many members; extracting names/RxCUIs is limited to what the API provides under drugMemberGroup.drugMember[].minConcept.
- Network or RxNav service issues will surface as API Error messages in the status output.

## Troubleshooting
- No members returned: Verify the class_id corresponds to the chosen class_system (e.g., use an ATC class with ATC as the source).
- Status shows 'Error: Class ID cannot be empty': Provide a non-empty class_id.
- Status shows 'API Error: ...': Check network connectivity and that the RxNav service is reachable; retry or try a different class_system.
- members_rxcui or members_name are empty arrays: The class may have no members under that source, or the API structure lacked drugMemberGroup/drugMember for this class.
