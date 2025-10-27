# RxClass Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Searches the RxClass database for drug classes by class name. It returns a JSON string containing the search term and the raw results from the RxClass API, along with a status message. Handles empty inputs and API errors gracefully.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxClassSearch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to discover RxClass entries (e.g., to find class IDs and names) starting from a class name like 'ACE Inhibitors'. Typical workflow: run this node to get candidate classes, inspect the results to identify a classId, then feed that classId into nodes such as RxClass Information or RxClass Members for detailed data.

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
<tr><td style="word-wrap: break-word;">class_name</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The drug class name to search for in RxClass. Should be a non-empty string.</td><td style="word-wrap: break-word;">ACE Inhibitors</td></tr>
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
<tr><td style="word-wrap: break-word;">class_search_results</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON string with the shape {"search_term": <input>, "results": <RxClass API response>}. Contains the raw RxClass search results.</td><td style="word-wrap: break-word;">{"search_term": "ACE Inhibitors", "results": {"rxclassMinConceptList": { ... }}}</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message indicating success or describing an error.</td><td style="word-wrap: break-word;">Successfully searched RxClass for 'ACE Inhibitors'</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Input must not be empty; an empty class_name returns '{}' and an error status.
- Output results are serialized as a JSON string; downstream nodes expecting specific fields may require parsing.
- API errors are returned within the results JSON (including an 'error' field) and reflected in the status message.
- This node searches by name only; if no results are found, consider alternative spellings or broader terms.

## Troubleshooting
- No results found: Try alternative spellings or related class names (e.g., 'Angiotensin-Converting Enzyme Inhibitors').
- Status shows 'Error: Class name cannot be empty': Provide a non-empty class_name.
- Status shows 'API Error: ...': There may be a network issue or the RxClass service is unavailable. Retry later or verify connectivity.
- Downstream nodes need a class_id but you only have this node's JSON: Parse the class_search_results string to extract relevant fields (e.g., classId) before passing to other nodes.
