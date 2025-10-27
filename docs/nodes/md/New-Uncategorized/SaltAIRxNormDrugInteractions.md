# RxNorm Drug Interactions

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches drug interaction-related data for one or more RxNorm CUIs using a selected relationship type. Accepts a single RxCUI or a JSON array of RxCUIs and returns a JSON string mapping each input RxCUI to its interaction data. Designed as a utility node to explore relationships/joined data exposed by the RxNorm API.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIRxNormDrugInteractions.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to retrieve interaction-related relationship data for drugs identified by RxCUIs. It fits into workflows where you first search or resolve RxCUIs (e.g., via search or NDC lookup), then query interactions for those CUIs using a specific RxNorm relationship type (e.g., has_precise_ingredient, contained_in). The output is a JSON string suitable for downstream parsing, filtering, or visualization.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| rxcui| True| STRING | RxNorm Concept Unique Identifier(s). Provide either a single RxCUI as a plain string (e.g., "161") or a JSON array string of RxCUIs (e.g., "[161, 1234]"). | [161] |
| relationship_type| True| CHOICE | The RxNorm relationship type to query. Determines which related entities are returned for each RxCUI. | contained_in |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| drug_interactions| STRING | A JSON string with the structure {"rxcui": [<input_rxcuis>], "relationship_type": "<selected>", "data": {"<rxcui>": <result>, ...}} containing the interaction-related results from the RxNorm API. | {"rxcui": ["161"], "relationship_type": "contained_in", "data": {"161": {"...": "..."}}} |
| status| STRING | A human-readable message indicating success or describing an error. | Successfully retrieved drug interactions for RXCUI ['161'] with relationship type contained_in |

## Important Notes
- Provide rxcui as either a single value (e.g., "161") or a JSON array string (e.g., "[161, 313]"). Empty input returns an error.
- relationship_type is required and must be one of the supported RxNorm relationship types such as: boss_of, consists_of, constitutes, contained_in, contains, dose_form_of, doseformgroup_of, form_of, has_boss, has_dose_form, has_doseformgroup, has_form, has_ingredient, has_ingredients, has_part, has_precise_ingredient, has_quantified_form, has_tradename, ingredient_of, ingredients_of, inverse_isa, isa, part_of, precise_ingredient_of, quantified_form_of, reformulated_to, reformulation_of, tradename_of.
- The node aggregates results across multiple RxCUIs into a single JSON output under data, keyed by each RxCUI.
- This node depends on the RxNorm API via the internal RxNormAPI client; network/API availability and RxNorm coverage affect results.
- Outputs are JSON strings; downstream nodes may need to parse the JSON to extract specific fields.

## Troubleshooting
- If status reports 'Error: RXCUI cannot be empty', ensure rxcui is non-empty and correctly formatted (plain string or JSON array string).
- If the response is empty or missing expected fields, confirm the chosen relationship_type is valid for the given RxCUI(s). Not all relationships exist for all concepts.
- If status indicates an API Error, retry later or verify network connectivity and that the input RxCUIs are valid.
- If you provided a list, ensure it's valid JSON (e.g., "[161, 313]"), not a Python list literal with quotes missing or extra characters.
- If downstream parsing fails, verify that drug_interactions is a stringified JSON and parse it before further processing.
