# Lazy Index Switch

Selects and outputs one value from up to 10 inputs based on an integer index. Uses lazy evaluation, meaning only the selected input is actually requested/computed, which helps avoid unnecessary upstream processing.

![Preview](../../images/Logic/Condition/SaltLazyIndexSwitch.png)

## Usage

Use this node when you have multiple candidate inputs (of any type) and want to route exactly one of them forward based on an index. Common in workflows that branch by configuration or iteration where only one branch should be evaluated. Set the index (0–9) and provide the corresponding value inputs; only the chosen value will be pulled.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| index| True| INT | Zero-based selector for which value input to output. Valid range is 0 to 9. Defaults to 0. | 2 |
| value0| True| WILDCARD | Value returned when index is 0. Accepts any type (image, mask, model, number, string, etc.). Lazily evaluated. | Any supported type |
| value1| False| WILDCARD | Value returned when index is 1. Lazily evaluated. | Any supported type |
| value2| False| WILDCARD | Value returned when index is 2. Lazily evaluated. | Any supported type |
| value3| False| WILDCARD | Value returned when index is 3. Lazily evaluated. | Any supported type |
| value4| False| WILDCARD | Value returned when index is 4. Lazily evaluated. | Any supported type |
| value5| False| WILDCARD | Value returned when index is 5. Lazily evaluated. | Any supported type |
| value6| False| WILDCARD | Value returned when index is 6. Lazily evaluated. | Any supported type |
| value7| False| WILDCARD | Value returned when index is 7. Lazily evaluated. | Any supported type |
| value8| False| WILDCARD | Value returned when index is 8. Lazily evaluated. | Any supported type |
| value9| False| WILDCARD | Value returned when index is 9. Lazily evaluated. | Any supported type |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The selected input corresponding to the current index. | The exact value from value2 when index=2 |

## Important Notes
- Only the input corresponding to the current index is requested/computed (lazy evaluation).
- Index range is 0–9. Ensure the selected index has a corresponding value input connected.
- value0 is required; value1–value9 are optional.
- Output type matches the selected input (WILDCARD). Ensure downstream nodes accept that type.
- Default index is 0; if unchanged, it will select value0.

## Troubleshooting
- Selected value not produced: Verify the index points to a connected value input (e.g., index=3 requires value3).
- Type mismatch downstream: Ensure all possible value inputs provide a compatible type for connected downstream nodes.
- Out-of-range index behavior: Keep index within 0–9 to avoid invalid selection.
- Unexpected recomputation: Remember only the chosen value is evaluated; changes to index will cause a different input to be requested.
