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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| class_id| True| STRING | The RxClass identifier for the class whose members you want to retrieve. This ID comes from RxClass and depends on the classification system/source. | 100 |
| class_system| True| SELECT | The classification source (relaSource) to use when fetching class members. Options are dynamically fetched from RxClass (e.g., ATC, MEDRT, VA, SNOMEDCT, etc.). | ATC |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| class_members| STRING | JSON string containing the full API response for the class members, wrapped with the provided class_id. | {"class_id": "100", "data": {"drugMemberGroup": {"drugMember": [...]}}} |
| members_rxcui| STRING | JSON array of the RxCUI values extracted from each member's minConcept. | ["83367", "617314"] |
| members_name| STRING | JSON array of the member drug names extracted from each member's minConcept. | ["Lisinopril", "Enalapril"] |
| status| STRING | Human-readable status message indicating success or the error encountered. | Successfully retrieved RxClass members for class ID 100 |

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
