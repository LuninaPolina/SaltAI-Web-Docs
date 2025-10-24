# Halt Execution

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Stops a running workflow on demand or based on a condition. It can either cancel the entire prompt immediately or block only the downstream execution from this point. When not triggered (disabled or no input), it simply passes the input through unchanged and annotates the UI with a status message.</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/New-Uncategorized/SaltHaltExecution.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Place this node inline on the data path you may want to stop. Use it as a passthrough: connect the data you want to potentially halt to Input and route its Output forward. Optionally connect a dependency to Run_After to enforce execution order. Toggle Disable via UI or wire it to logic (e.g., an IF/condition) to control when halting occurs. Choose the method: Cancel Prompt to stop everything immediately, or Block Execution to prevent only nodes after this one from running.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| disable| True| BOOLEAN | If True, halting is disabled and the node passes the input through. If False, the node will halt execution when triggered. | False |
| method| True| BOOLEAN | Halting method. Off (Cancel Prompt): immediately interrupt the entire prompt. On (Block Execution): allow the workflow to continue elsewhere but prevent any nodes connected after this one from executing. | True |
| alert_on_trigger| True| BOOLEAN | If True and the node halts, also raise an alert/exception to ensure no further cached execution continues. Useful for clearly surfacing the stop condition. | True |
| input| True| ANY | The data stream to pass through or halt. This must be connected for the node to act as a halting point. | image tensor, text, conditioning, etc. |
| run_after| False| ANY | Optional dependency-only input to enforce that this node runs after a specific node. Does not affect data; used purely for execution order. | any output from a node you want this to follow |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| *| ANY | Passes through the input unchanged when not halting. If Cancel Prompt is triggered, downstream receives a null/empty value. If Block Execution is triggered, a control signal is emitted to prevent downstream nodes from running (supported environments only). | same as input when not halted; null/control signal when halted |

## Important Notes
- Method behavior: Cancel Prompt stops the entire prompt immediately; Block Execution prevents only subsequent nodes connected to this output from running.
- This node only halts when Disable is False and Input is connected. If Disable is True or Input is empty, it passes data through.
- Alert_On_Trigger raises an alert/exception when halting, ensuring no further cached execution proceeds. Disable it if you prefer a silent stop.
- Block Execution requires a compatible runtime that supports execution blocking. In older environments, attempting to use Block Execution may result in an error and not block as expected.
- Run_After is for ordering only; it does not influence the data path or halting logic.
- Place this node in-line with the data you intend to control. If it is not on a branch’s path, that branch will not be affected.

## Troubleshooting
- Halting does not occur: Ensure Disable is False, Input is connected, and the node is placed on the path you intend to control.
- Downstream nodes still execute after Block Execution: Verify your environment supports execution blocking and that nodes are connected after this node’s output.
- Error about blocking not supported: Update your ComfyUI/runtime to a version that supports execution blocking.
- Entire workflow stops unexpectedly: If you only want to block downstream, switch Method to Block Execution. Also consider turning off Alert_On_Trigger to avoid raising a global exception.
- Prompt continues when it should halt: Confirm the condition feeding Disable is correct (e.g., IF/selector logic) and that method is set as intended.
- Ordering issues: Use Run_After to guarantee this node executes after specific dependencies when lazy/deferred execution causes unexpected order.
