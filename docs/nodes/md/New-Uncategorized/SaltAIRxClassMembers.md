# RxClass Members

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Retrieves the member drugs of a specified RxClass and returns both the full API payload and convenient extracted lists of member RxCUIs and names. Useful for exploring which drugs belong to a drug class from sources like ATC or other supported classification systems.</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/New-Uncategorized/SaltAIRxClassMembers.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Use when you have an RxClass identifier and want to list the drugs that belong to that class. Typically, first find or confirm a class via RxClass Search or RxClass Information nodes, then pass the class_id here. Choose the classification system (e.g., ATC) from the provided dropdown to scope which relationships are used for membership.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| class_id| True| STRING | The RxClass identifier whose member drugs you want to retrieve. Often obtained from prior class search/info steps. | 100 |
| class_system| True| CHOICE | The classification/relationship source to use when fetching class members. Select from the dropdown populated by the node (e.g., ATC and other supported systems). | ATC |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| class_members| STRING | JSON string containing the full class members response, including the class_id and data returned by RxNorm. | {"class_id": "100", "data": {"drugMemberGroup": {"drugMember": [...]}}} |
| members_rxcui| STRING | JSON stringified list of member drug RxCUIs extracted from the response. | ["83367", "617314", "310798"] |
| members_name| STRING | JSON stringified list of member drug names extracted from the response. | ["lisinopril", "enalapril", "ramipril"] |
| status| STRING | Human-readable status or error message summarizing the result. | Successfully retrieved RxClass members for class ID 100 |

## Important Notes
- Ensure class_id is not empty; an empty value returns empty outputs with an error status.
- class_system options are sourced from the underlying RxNorm API helper and may include systems like ATC; select the one relevant to your analysis.
- Outputs members_rxcui and members_name are JSON-encoded lists; parse them if you need array structures downstream.
- The full class_members payload mirrors the RxNorm response structure and may include nested fields such as drugMemberGroup.drugMember.

## Troubleshooting
- If class_members is "{}" and lists are empty, verify the class_id is valid and not blank.
- If status contains an API Error, try a different class_system or check network/API availability.
- If members_rxcui and members_name are empty but no error is shown, the chosen class may not have members within the selected class_system.
- If parsing issues occur, remember that outputs are strings; parse the JSON to obtain structured lists or objects.
