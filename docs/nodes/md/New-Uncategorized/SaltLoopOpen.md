# Loop Open

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Starts a generic loop that can function as a For loop, a While loop, or a combination of both. It emits a LOOP context object along with up to four data channels that are carried across iterations when wired through a matching Loop Close node. Execution is blocked if the starting condition evaluates to False.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltLoopOpen.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to repeat a section of your workflow. Connect its LOOP output to the LOOP input of a Loop Close node, and wire any data/aux outputs you want to persist across iterations into the corresponding inputs of the Loop Close node. Configure Start, Step, End for fixed-iteration loops, and/or set a Condition (string expression) for conditional continuation. Use index_override to jump to a specific iteration or implement custom stepping.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| start| True| INT | Initial loop index (starting counter value). | 1 |
| step| True| INT | Amount to increment or decrement the index each iteration. Set to 0 for a pure While-style loop driven only by Condition. | 1 |
| end| True| INT | Target value for loop completion when using Step-based iteration. The loop considers completion when the index crosses End according to Step direction. | 10 |
| condition| True| STRING | A boolean expression (as a string) evaluated each iteration. When True, the loop proceeds; when False, execution is blocked and the loop does not run. Leave empty to treat as True. | index <= end and condition_open is not False |
| index_override| False| ANY | Manually override the current index to control iteration flow (e.g., custom stepping or resetting). | 5 |
| data| False| ANY | Primary data payload to iterate on and carry between iterations via Loop Close. | {'images': ['img1', 'img2']} |
| aux| False| ANY | Auxiliary payload carried between iterations. | {'counter': 0} |
| aux2| False| ANY | Additional auxiliary payload carried between iterations. | state-A |
| aux3| False| ANY | Additional auxiliary payload carried between iterations. | {'progress': 0.4} |
| aux4| False| ANY | Additional auxiliary payload carried between iterations. | ['a', 'b', 'c'] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| LOOP| ANY | Loop context object containing the current iteration state. Connect to the LOOP input of a Loop Close node. | {'id': 123, 'start': 1, 'end': 10, 'step': 1, 'index': 1, 'finished': False, 'last_id': 456} |
| data| ANY | Pass-through of the data input for use and persistence across iterations when wired through Loop Close. | {'images': ['img1', 'img2']} |
| aux| ANY | Pass-through of the aux input for use and persistence across iterations when wired through Loop Close. | {'counter': 0} |
| aux2| ANY | Additional auxiliary channel. | state-A |
| aux3| ANY | Additional auxiliary channel. | {'progress': 0.4} |
| aux4| ANY | Additional auxiliary channel. | ['a', 'b', 'c'] |

## Important Notes
- Condition is a string expression that is evaluated each iteration; an empty string is treated as True.
- For-loop behavior: set Start, Step (positive or negative), and End. Completion is determined by the index moving past End according to Step's sign.
- While-loop behavior: set Step to 0 and use Condition to control continuation. If Condition remains True indefinitely, you may create an infinite loop.
- Execution is blocked if Condition evaluates to False before the loop starts. Ensure your ComfyUI supports execution blocking; otherwise, update to a newer version.
- To persist and update data across iterations, wire the corresponding outputs (data/aux/aux2/aux3/aux4) from Loop Open to the matching inputs on Loop Close.
- index_override lets you jump or custom-step the index. Use carefully to avoid skipping required processing or missing termination conditions.

## Troubleshooting
- Loop never starts: Verify Condition evaluates to True on the first iteration and that Start/Step/End are configured correctly.
- Loop does not stop: If using While-style (Step = 0), ensure Condition eventually becomes False. If using For-style, confirm Step sign aligns with Start→End direction.
- Data not updating across iterations: Make sure you have connected the corresponding outputs from Loop Open to the inputs of Loop Close so values are fed back.
- Execution error or no blocking: Your ComfyUI may be outdated and not support execution blocking. Update ComfyUI to a version compatible with Loop mechanics.
- Unexpected index jumps: Check if index_override is being fed mid-loop by another node; remove or adjust that input if not intended.
- Condition errors: Ensure your condition string references valid variables (e.g., index, start, end, step) and results in a boolean value.
