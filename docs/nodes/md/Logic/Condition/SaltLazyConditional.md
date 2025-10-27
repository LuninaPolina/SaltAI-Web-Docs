# Lazy Conditional

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates up to 10 condition/value pairs in order and returns the first value whose corresponding condition is true. Uses lazy evaluation so only the value for the selected branch (and any required conditions) is computed/requested, which helps avoid unnecessary processing.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Logic/Condition/SaltLazyConditional.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to build if/elif/else-style logic in your graph. Connect conditionN inputs (booleans) and their matching valueN branches. The node checks condition1 through condition10 in order and outputs the first matching value. If no conditions are true, it returns the else value. This is ideal when branch computations are expensive and should only be executed if needed.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| condition1| False| BOOLEAN | First condition to test. If true, value1 is selected. | True |
| value1| False| WILDCARD | Value to output if condition1 is true. Lazily evaluated. | Branch A output |
| condition2| False| BOOLEAN | Second condition to test (checked only if condition1 is false). | False |
| value2| False| WILDCARD | Value to output if condition2 is true. Lazily evaluated. | Branch B output |
| condition3| False| BOOLEAN | Third condition to test (checked after condition2). | False |
| value3| False| WILDCARD | Value to output if condition3 is true. Lazily evaluated. | 123 |
| condition4| False| BOOLEAN | Fourth condition to test. | False |
| value4| False| WILDCARD | Value to output if condition4 is true. Lazily evaluated. | {'key': 'value'} |
| condition5| False| BOOLEAN | Fifth condition to test. | False |
| value5| False| WILDCARD | Value to output if condition5 is true. Lazily evaluated. | Branch E output |
| condition6| False| BOOLEAN | Sixth condition to test. | False |
| value6| False| WILDCARD | Value to output if condition6 is true. Lazily evaluated. | Branch F output |
| condition7| False| BOOLEAN | Seventh condition to test. | False |
| value7| False| WILDCARD | Value to output if condition7 is true. Lazily evaluated. | Branch G output |
| condition8| False| BOOLEAN | Eighth condition to test. | False |
| value8| False| WILDCARD | Value to output if condition8 is true. Lazily evaluated. | Branch H output |
| condition9| False| BOOLEAN | Ninth condition to test. | False |
| value9| False| WILDCARD | Value to output if condition9 is true. Lazily evaluated. | Branch I output |
| condition10| False| BOOLEAN | Tenth condition to test. | False |
| value10| False| WILDCARD | Value to output if condition10 is true. Lazily evaluated. | Branch J output |
| else| False| WILDCARD | Fallback value if none of the conditions are true. Lazily evaluated. | Default output |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The selected output from the first true condition's matching value, or the else value if no conditions are true. | Branch A output |

## Important Notes
- Order matters: the node returns the value for the first condition that evaluates to true.
- All inputs are optional by design, but missing required ones will be requested at runtime due to lazy evaluation.
- Only the selected branch's value is evaluated; other branches are not computed, which can save processing time.
- If no conditions are true and the else input is not provided, the output will be None.
- WILDCARD means any type can be passed, but ensure downstream nodes accept the type that will be produced.
- Conditions 2–10 are marked as lazy and forceInput; they should be connected if you intend to use them.

## Troubleshooting
- Output is None: No conditions were true and 'else' was not connected; provide an else value.
- Node keeps requesting inputs: A required condition/value for the current evaluation path is missing; connect the requested input.
- Unexpected branch selected: Verify the boolean values and the order of conditions; the first true condition wins.
- Downstream type errors: Ensure all possible branch outputs are of a type compatible with downstream nodes.
- Performance not improving: Confirm heavy computations are placed behind branch values so they are only evaluated when their condition is true.
