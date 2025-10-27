# RxNorm Concept Info

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves detailed information for a specific RxNorm concept (RxCUI) selected from a provided list. You can choose the type of information to fetch, including the concept name, linked NDCs, core properties, or a broad set of related data. Returns a formatted JSON payload, the selected RxCUI, and a status message.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxNormConceptInfo.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after you have a list of RxCUIs (e.g., from a prior search) and need specific details about one of them. Provide the RxCUIs as a JSON-encoded array string, select which index to target, and choose the info type. Useful for enriching a selected drug concept with properties, checking NDC mappings, or exploring related relationships.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| rxcuis| True| STRING | JSON-encoded array of RxCUIs to choose from. The node will parse this string and select one RxCUI by index. | ["161", "313", "856905"] |
| selected_rxcui| True| INT | Zero-based index into the provided RxCUI list specifying which RxCUI to query. | 0 |
| info_type| True| ['name', 'ndcs', 'properties', 'all_related'] | Type of information to retrieve for the selected RxCUI: 'name' (RxNorm name), 'ndcs' (linked National Drug Codes), 'properties' (concept properties), or 'all_related' (comprehensive related info). | properties |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| concept_info| STRING | Formatted JSON string containing the requested data. Includes the selected RxCUI, the info_type, and the returned data. | {
  "rxcui": "161",
  "info_type": "properties",
  "data": { ... }
} |
| rxcui| STRING | The selected RxCUI used for the lookup. | 161 |
| status| STRING | Operation result message indicating success or the specific error encountered. | Successfully retrieved properties for RXCUI 161 |

## Important Notes
- Input 'rxcuis' must be a valid JSON array string. Example: ["161", "313"].
- If 'selected_rxcui' is outside the bounds of the list, the node returns an 'Error: Selected RXCUI index out of range'.
- If the selected RxCUI is empty or whitespace, the node returns 'Error: RXCUI cannot be empty'.
- The 'info_type' is restricted to: name, ndcs, properties, all_related. Any other value returns an error.
- On upstream API failures, the node returns a JSON error payload in 'concept_info' and a status starting with 'API Error: ...'.

## Troubleshooting
- Invalid JSON in 'rxcuis': Ensure the value is a properly formatted JSON array string (e.g., "[\"161\", \"313\"]").
- Index out of range: Adjust 'selected_rxcui' to be within 0 and len(rxcuis)-1.
- Empty RxCUI: Verify the selected element in the 'rxcuis' array is a non-empty string.
- API Error in status: Confirm the RxCUI is valid and try again later; check network or service availability.
- Unexpected error message: Review the 'status' text for details and validate all input types and values.
