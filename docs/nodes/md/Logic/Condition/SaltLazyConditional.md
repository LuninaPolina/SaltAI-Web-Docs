# Lazy Conditional

Evaluates up to 10 boolean conditions in order and returns the corresponding value for the first true condition. If no conditions are true, it returns the Else value. It supports lazy evaluation so only the necessary condition(s) and the selected value are computed, avoiding unnecessary processing of unselected branches.

![Preview](../../images/Logic/Condition/SaltLazyConditional.png)

## Usage

Use this node to select the first matching value from up to 10 condition/value pairs, evaluated in order. It short-circuits: only the conditions and the single value that are needed will be evaluated/computed. If no conditions are true, it outputs the Else value. Commonly used to route data or heavy subgraphs based on runtime booleans without executing unused branches.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| value1| False| WILDCARD | Candidate output if condition1 is true. Marked lazy so it is only computed if selected. | Any type (e.g., IMAGE, STRING, MODEL) |
| condition1| False| BOOLEAN | First condition (must be connected when requested). If true, value1 is selected and no further conditions are evaluated. | true |
| value2| False| WILDCARD | Candidate output if condition2 is true (lazy). | Any type matching other values |
| condition2| False| BOOLEAN | Second condition (lazy, must be connected when requested). | false |
| value3| False| WILDCARD | Candidate output if condition3 is true (lazy). | Any type matching other values |
| condition3| False| BOOLEAN | Third condition (lazy, must be connected when requested). | false |
| value4| False| WILDCARD | Candidate output if condition4 is true (lazy). | Any type matching other values |
| condition4| False| BOOLEAN | Fourth condition (lazy, must be connected when requested). | false |
| value5| False| WILDCARD | Candidate output if condition5 is true (lazy). | Any type matching other values |
| condition5| False| BOOLEAN | Fifth condition (lazy, must be connected when requested). | false |
| value6| False| WILDCARD | Candidate output if condition6 is true (lazy). | Any type matching other values |
| condition6| False| BOOLEAN | Sixth condition (lazy, must be connected when requested). | false |
| value7| False| WILDCARD | Candidate output if condition7 is true (lazy). | Any type matching other values |
| condition7| False| BOOLEAN | Seventh condition (lazy, must be connected when requested). | false |
| value8| False| WILDCARD | Candidate output if condition8 is true (lazy). | Any type matching other values |
| condition8| False| BOOLEAN | Eighth condition (lazy, must be connected when requested). | false |
| value9| False| WILDCARD | Candidate output if condition9 is true (lazy). | Any type matching other values |
| condition9| False| BOOLEAN | Ninth condition (lazy, must be connected when requested). | false |
| value10| False| WILDCARD | Candidate output if condition10 is true (lazy). | Any type matching other values |
| condition10| False| BOOLEAN | Tenth condition (lazy, must be connected when requested). | false |
| else| False| WILDCARD | Returned if none of the conditions are true (lazy). | Fallback value of the same type as other values |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The first value whose paired condition is true, or the Else value if none match. | The selected value (e.g., an IMAGE if your value inputs are images) |

## Important Notes
- All provided value inputs should be of the same type; the output type follows the connected values.
- Conditions are evaluated in order from condition1 to condition10 and short-circuit on the first true condition.
- Inputs are optional to enable laziness, but when a specific condition/value is needed the node will request that exact input to be connected (forceInput).
- If no conditions are true, ensure the Else input is connected; otherwise the output may be empty or error-prone.
- This node is variant-enabled and accepts WILDCARD types, but the selected branch determines the runtime type of the output.

## Troubleshooting
- Node keeps asking for 'conditionN': Connect that specific condition input; conditions must be provided in order until the deciding one.
- Node asks for 'valueN': The corresponding conditionN evaluated to true; connect valueN with a value of the intended type.
- Output is None or unexpected: Ensure at least one condition/value pair or the Else input is connected, and that conditions produce proper BOOLEAN values.
- Type mismatch downstream: Ensure all possible value inputs are the same type so downstream nodes receive a consistent type.
- Unexpected branch selection: Verify the boolean logic feeding condition inputs and the evaluation order (condition1 first, then 2, etc.).
