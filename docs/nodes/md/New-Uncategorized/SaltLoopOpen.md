# Loop Open

Initializes a generic loop that can function as a for-loop, while-loop, or a combination of both. It emits a LOOP control dictionary plus pass-through data slots to be preserved across iterations when wired to a Loop Close node. The loop executes only if the provided condition evaluates to True; otherwise, execution is blocked.

![Preview](../../images/New-Uncategorized/SaltLoopOpen.png)

## Usage

Use this node to start a looped section of your workflow. Connect its LOOP output to the LOOP input of a Loop Close node, and wire any data/aux outputs into the matching inputs on Loop Close to maintain state across iterations. Configure start/step/end for for-loop style iteration, set step to 0 with a condition for a while-loop, or use both for a mixed stop condition. Optionally override the current index mid-execution via index_override to jump or reset the loop.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| start| True| INT | Initial loop counter value. | 1 |
| step| True| INT | Amount to increment/decrement the counter each iteration. Set to 0 for a pure while-loop. | 1 |
| end| True| INT | Target boundary at which the loop should stop. Combined with step to determine completion. | 10 |
| condition| True| STRING | Boolean expression evaluated each iteration. If True, the loop proceeds; if False, execution is blocked. Empty string defaults to True. | index < end and (step != 0 or some_flag == True) |
| index_override| False| * | Manually override the current loop index to implement custom stepping, skipping, or resetting. | 5 |
| data| False| * | Primary data payload to carry through the loop. Wire to Loop Close to persist modifications. | Any object (e.g., image tensor, list, dict) |
| aux| False| * | Auxiliary data payload to iterate/persist alongside data. | Any object |
| aux2| False| * | Additional auxiliary slot to persist through iterations. | Any object |
| aux3| False| * | Additional auxiliary slot to persist through iterations. | Any object |
| aux4| False| * | Additional auxiliary slot to persist through iterations. | Any object |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| LOOP| * | Loop control dictionary with metadata (e.g., id, index, start, step, end, finished). Connect to Loop Close to drive iteration. | {"id":"...","index":1,"start":1,"step":1,"end":10,"finished":false,...} |
| data| * | Pass-through of the data input for persistence across iterations. | Same type/value as input data |
| aux| * | Pass-through of the aux input for persistence across iterations. | Same type/value as input aux |
| aux2| * | Pass-through of aux2 input. | Same type/value as input aux2 |
| aux3| * | Pass-through of aux3 input. | Same type/value as input aux3 |
| aux4| * | Pass-through of aux4 input. | Same type/value as input aux4 |

## Important Notes
- Condition is evaluated using a safe expression evaluator against available variables like index, start, step, end, finished, id, and any provided kwargs (including data/aux).
- For a pure while-loop, set step to 0 and supply a condition (e.g., index < 100). For a for-loop, set condition to True and use start/step/end for iteration bounds.
- Execution is blocked (no downstream run) when condition evaluates to False at the Loop Open stage; ensure your ComfyUI version supports execution blocking as required by this node.
- The finished flag is set based on start/step/end direction: positive step stops when end - index <= 0; negative step stops when end - index >= 0.
- Use index_override to jump to or reset a specific index during iteration, enabling complex stepping or recovery logic.
- To persist data across iterations, wire the data/aux outputs from Loop Open into the matching inputs on Loop Close and return them back to Loop Open on the next iteration via Loop Close outputs.

## Troubleshooting
- Loop never starts: Verify condition evaluates to True on the first evaluation (empty string defaults to True). Check that start/step/end and condition are consistent.
- Loop stops too soon or too late: Revisit step sign and end boundary; ensure your condition does not prematurely evaluate to False.
- Execution blocked error: Update ComfyUI to a version that supports execution blocking; this node relies on newer execution inversion mechanics.
- Data not persisting between iterations: Ensure data/aux outputs from Loop Open are wired to matching inputs on Loop Close and that Loop Close feeds them back appropriately.
- Index not changing: Confirm step is non-zero for for-loop behavior or manage index via Loop Close/feedback or index_override for while-loop scenarios.
