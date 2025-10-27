# Lazy Index Switch

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Selects and forwards exactly one of up to 10 input values based on an integer index. Inputs are lazy, so only the selected input is evaluated/resolved, which saves compute on unused branches. Works with any data type via a wildcard port.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltLazyIndexSwitch.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to route one of several candidate values downstream by index, e.g., to choose among multiple generated images, prompts, or parameters. Set the index (0–9) to pick the corresponding valueN input; only that branch is computed. Ideal for building efficient switchboards and multi-branch logic without incurring the cost of computing all branches.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| index| True| INT | Zero-based index selecting which valueN input to output. Constrained to 0–9. | 3 |
| value0| True| WILDCARD | Candidate value for index 0. Lazily evaluated; only computed if index is 0. | Any supported type (e.g., IMAGE, STRING, CLIP, etc.) |
| value1| False| WILDCARD | Candidate value for index 1. Lazily evaluated; only computed if index is 1. | Any supported type |
| value2| False| WILDCARD | Candidate value for index 2. Lazily evaluated; only computed if index is 2. | Any supported type |
| value3| False| WILDCARD | Candidate value for index 3. Lazily evaluated; only computed if index is 3. | Any supported type |
| value4| False| WILDCARD | Candidate value for index 4. Lazily evaluated; only computed if index is 4. | Any supported type |
| value5| False| WILDCARD | Candidate value for index 5. Lazily evaluated; only computed if index is 5. | Any supported type |
| value6| False| WILDCARD | Candidate value for index 6. Lazily evaluated; only computed if index is 6. | Any supported type |
| value7| False| WILDCARD | Candidate value for index 7. Lazily evaluated; only computed if index is 7. | Any supported type |
| value8| False| WILDCARD | Candidate value for index 8. Lazily evaluated; only computed if index is 8. | Any supported type |
| value9| False| WILDCARD | Candidate value for index 9. Lazily evaluated; only computed if index is 9. | Any supported type |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The selected value corresponding to the provided index (valueN). Type matches the chosen input. | If index=0 and value0 is an IMAGE, output is that IMAGE |

## Important Notes
- The index must point to a connected/provided valueN input; otherwise the output will be None.
- Only the selected input is evaluated due to lazy inputs, reducing compute on unused branches.
- Index range is limited to 0–9 by design.
- Wildcard typing means the output type is exactly the type of the selected input; ensure downstream nodes accept that type.

## Troubleshooting
- Output is None: Ensure the index corresponds to a connected valueN input (e.g., if index=4, connect value4).
- Unexpected type downstream: Verify the selected valueN’s type matches what the next node expects.
- Nothing seems to compute: Confirm the chosen branch is properly connected; non-selected branches will not execute due to lazy evaluation.
- Index out of desired range: Adjust the index to 0–9; other values are not allowed.
