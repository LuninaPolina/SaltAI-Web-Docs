# Loop Close

Closes a Salt loop region and decides whether the loop should continue or finish. It evaluates a condition using the loop state and any data passed through, and when the loop completes it outputs a boolean flag plus the final values of your looped data.

![Preview](../../images/New-Uncategorized/SaltLoopClose.png)

## Usage

Use this node together with Loop Open. Connect the LOOP output from Loop Open to this node’s LOOP input. Wire any data/aux outputs from Loop Open into the matching inputs on Loop Close to preserve and update them across iterations. Set a condition to determine whether the loop should continue. When the loop finishes (either the iteration range ends or the condition evaluates to False), FINISHED? becomes True and the final data/aux values are emitted.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| LOOP| True| any | The loop state dictionary coming from Loop Open. Provides variables like index, start, step, end, finished, and internal identifiers for the current loop iteration. | Connect from Loop Open → LOOP |
| condition| True| STRING | Expression that must evaluate to True to continue looping. If empty, it is treated as True. You can reference loop variables (e.g., index, start, end, step, finished) and any passed data/aux. | index < end and not finished |
| data| False| any | Primary data being iterated or accumulated across the loop. Connect the matching output from Loop Open to preserve and update it each iteration. | An image, list, number, or custom object carried through the loop |
| aux| False| any | Auxiliary data to carry/update across iterations. Connect from Loop Open if you need to persist state. | Running counter, buffer, metadata |
| aux2| False| any | Additional auxiliary slot for looped state. | Temporary results |
| aux3| False| any | Additional auxiliary slot for looped state. | Flags or parameters |
| aux4| False| any | Additional auxiliary slot for looped state. | Intermediate data |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| FINISHED?| BOOLEAN | True when the loop has completed (no more iterations). False while the loop is continuing. | True |
| data| any | Final value of the primary data after the loop completes, if provided. | Processed image or accumulated list |
| aux| any | Final value of the first auxiliary data slot. | Final counter value |
| aux2| any | Final value of the second auxiliary data slot. | Final temporary results |
| aux3| any | Final value of the third auxiliary data slot. | Final flags or parameters |
| aux4| any | Final value of the fourth auxiliary data slot. | Final intermediate data |

## Important Notes
- Loops require an updated ComfyUI that supports execution inversion (dynamic graph expansion).
- Connect the LOOP output from Loop Open directly to the LOOP input here; otherwise the loop cannot be formed.
- If the condition evaluates to False at Loop Close, the loop terminates and FINISHED? becomes True.
- Leave condition blank to treat it as True (unconditional continue until range completes).
- To persist data across iterations, wire the corresponding outputs from Loop Open to the matching inputs on Loop Close.
- Up to four auxiliary slots (aux through aux4) are available for additional loop state.
- If the loop cannot start due to condition failure at Loop Open, subsequent execution may be blocked by the environment.

## Troubleshooting
- FINISHED? never becomes True: Ensure your condition at Loop Close can eventually evaluate to False or that the iteration range from Loop Open reaches its end.
- Execution blocked or error mentioning ComfyUI version: Update ComfyUI to a version that supports execution inversion used by loop nodes.
- Data does not persist across iterations: Confirm that each data/aux output from Loop Open is connected to the matching input on Loop Close.
- Loop stops immediately: Check that the condition at Loop Close is not immediately False given your loop variables (e.g., index, start, step, end).
- Unexpected values in condition: Verify that you reference available loop variables correctly (e.g., index, start, step, end, finished) and that your data/aux inputs are connected.
- Aux outputs are None at the end: Make sure corresponding aux inputs are connected during the loop and are being updated by the nodes within the loop body.
