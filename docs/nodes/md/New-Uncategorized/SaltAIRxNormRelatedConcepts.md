# RxNorm Related Concepts

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Retrieves RxNorm concepts related to a given RxCUI by a specified relationship type. It calls the RxNorm service and returns a JSON string that includes the input RXCUI, the relationship type, and the related data. Useful for exploring ingredient, form, brand, and hierarchical relationships around a concept.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxNormRelatedConcepts.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after identifying an RxCUI (for example, via RxNorm Drug Search). Provide the RxCUI and a relationship type (e.g., has_precise_ingredient, contains, dose_form_of). The node returns a JSON string of related concepts and a status message for logging or UI feedback. Typical workflows include drug normalization, ingredient tracing, and mapping concepts across RxNorm relationships.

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
<tr><td style="word-wrap: break-word;">rxcui</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The RxNorm Concept Unique Identifier to query. Must be a non-empty string.</td><td style="word-wrap: break-word;">313</td></tr>
<tr><td style="word-wrap: break-word;">relationship_type</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The RxNorm relationship to follow from the given RxCUI. Must match a valid RxNorm relationship name (e.g., has_precise_ingredient, contains, dose_form_of, ingredient_of, tradename_of).</td><td style="word-wrap: break-word;">has_precise_ingredient</td></tr>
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
<tr><td style="word-wrap: break-word;">related_concepts</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string containing the query parameters (rxcui, relationship_type) and the related concepts returned by RxNorm.</td><td style="word-wrap: break-word;">{   "rxcui": "313",   "relationship_type": "has_precise_ingredient",   "data": { "relatedGroup": { "conceptGroup": [ ... ] } } }</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A human-readable status message indicating success or detailing an error.</td><td style="word-wrap: break-word;">Successfully retrieved has_precise_ingredient for RXCUI 313</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node returns data as a JSON string; parse it downstream if structured access is needed.
- The rxcui input cannot be empty; the node will return an error status if it is.
- The relationship_type must be a valid RxNorm relationship recognized by the RxNorm API; invalid values will yield an API error in the status.
- Results depend on external RxNorm services and may vary based on concept availability and service status.
- Common relationship examples include: has_precise_ingredient, contains, dose_form_of, has_tradename, ingredient_of, form_of, tradename_of, part_of.

## Troubleshooting
- Error: RXCUI cannot be empty: Ensure you provide a non-empty RxCUI string (e.g., from a prior search node).
- API Error: <message>: The relationship_type may be unsupported or the RxCUI invalid/inactive. Verify the value against RxNorm documentation and try a different relationship.
- Empty or unexpected data structure: Some RXCUIs may not have entries for the requested relationship. Try a broader or different relationship type.
- Network or rate-limit issues: If intermittent errors occur, retry later or reduce request frequency; this node relies on external RxNorm endpoints.
