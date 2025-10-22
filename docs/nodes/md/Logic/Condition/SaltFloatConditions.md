# Float Condition

Evaluates a comparison between two floating-point numbers and returns a boolean result. Supports standard operations: equals, not equals, less than, greater than, less than or equal, and greater than or equal. Designed for simple numeric checks to drive logic flows.

![Preview](../../images/Logic/Condition/SaltFloatConditions.png)

## Usage

Use this node when you need to compare two float values and branch or gate execution based on the outcome (e.g., threshold checks, range validations, progress comparisons). Integrate it before conditional routers or selectors to decide subsequent nodes to execute.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| a| True| FLOAT | First float value to compare. | 0.75 |
| b| True| FLOAT | Second float value to compare against. | 1.0 |
| operation| True| STRING (one of: ==, !=, <, >, <=, >=) | The comparison operation to apply between a and b. | >= |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| BOOLEAN | The boolean result of the selected comparison between a and b. | True |

## Important Notes
- Floating-point equality (==) can be unreliable due to precision; consider using >= or <= with thresholds when appropriate.
- Input ranges are limited to approximately ±1e12 with a step of 1.0. Values outside this range are not accepted.
- If an error occurs (e.g., invalid input), the node returns False.
- Comparisons involving NaN will evaluate to False for all operations except '!=' which will return True by IEEE rules.

## Troubleshooting
- Unexpected False on equality: Use a tolerance approach by checking |a - b| <= epsilon via other logic or by structuring comparisons with >= and <=.
- Node always returns False: Verify both inputs are valid floats and the chosen operation is one of the supported options.
- Results seem off near very small differences: Floating-point precision may be the cause; avoid direct '==' for near-equal values.
