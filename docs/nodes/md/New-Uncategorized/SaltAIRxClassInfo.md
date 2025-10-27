# RxClass Information

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves detailed information about a drug class from RxClass using a provided class ID. Returns the data as a JSON string along with a status message. Useful for inspecting metadata and attributes of a specific RxClass entry once you know its identifier.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxClassInfo.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after identifying a target class ID (for example, via an RxClass search node or prior step). Provide the RxClass identifier to fetch its information for reporting, validation, or downstream analysis steps.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| class_id| True| STRING | The RxClass identifier for the drug class you want information about. Must be a non-empty string. | 100 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| class_info| STRING | A JSON-formatted string containing the RxClass information associated with the provided class ID. | { "class_id": "100", "data": { ... } } |
| status| STRING | A human-readable status message indicating success or describing an error condition. | Successfully retrieved RxClass info for class ID 100 |

## Important Notes
- Input must be a valid, non-empty RxClass identifier; empty values will return an error status.
- The first output is a JSON string; downstream nodes expecting structured data may need to parse it.
- If the class ID is not found or an upstream service returns an error, the status will contain an error message and class_info may be an empty JSON object.
- This node does not search by class name; obtain the class ID beforehand (e.g., via an RxClass search node).
- Network connectivity and external service availability can affect results and response time.

## Troubleshooting
- If class_info is '{}': Verify the class_id is correct and non-empty, then retry.
- If status shows an API error: Check network access and try again later; consider reducing request frequency if rate-limited.
- If results are unexpected or incomplete: Confirm the class_id corresponds to the intended classification system and re-derive the ID using a search node.
- If downstream parsing fails: Ensure you parse the class_info string as JSON before further processing.
