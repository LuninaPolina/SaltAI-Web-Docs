# Halt Execution

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Stops a running workflow on demand or based on a condition. It can either cancel the entire prompt immediately or block only the downstream branch after this node. If not triggered, it simply passes its input through unchanged and shows a status message.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltHaltExecution.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Place this node inline within a data path you may want to stop. Use it to guard critical branches, abort on validation failures, or pause complex pipelines. For deterministic ordering, optionally connect any node’s output to the Run_After input so this node executes after that node completes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| disable| True| BOOLEAN | If True, prevents this node from halting. If False, halting behavior may trigger depending on other settings. | False |
| method| True| BOOLEAN | Halting mode. False = Cancel Prompt (interrupts execution globally). True = Block Execution (prevents any nodes connected after this node from running). | True |
| alert_on_trigger| True| BOOLEAN | If True and a halt occurs, raises an alert/exception to ensure no further cached nodes continue running. | True |
| input| True| any_type | Any data to pass through this node. Halting is only considered when this is not None. | image tensor or text or any object |
| run_after| False| any_type | Optional dependency input to force this node to execute after a specific upstream node. It does not affect data; used only for ordering. | link from another node’s output |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| *| any_type | Pass-through of the input when no halt occurs. If Cancel Prompt triggers, returns None. If Block Execution triggers, returns a special blocker token that prevents downstream execution. | same as input, or None, or a blocker object |

## Important Notes
- Disable set to True will always allow execution to continue; set it to False to enable halting.
- Halting is evaluated only when the input is not None; if input is None, the node continues and passes None.
- Method determines scope: Cancel Prompt interrupts the entire prompt; Block Execution only blocks downstream nodes connected after this node.
- Alert_On_Trigger raises an exception when a halt occurs to stop any further cached executions.
- Block Execution requires a ComfyUI version that supports ExecutionBlocker; otherwise an error will be raised.
- Use Run_After solely to control execution order; it does not modify the data path.
- The node displays a status message indicating whether execution continued or was halted/blocked.

## Troubleshooting
- Block Execution error: "Unable to block execution... update your ComfyUI" — update to a version that includes ExecutionBlocker support or switch to Cancel Prompt mode.
- Node doesn’t halt as expected — verify Disable is False, the Input is connected and not None, and that you selected the intended Method.
- Unexpected exception stopping the whole workflow — this is likely due to Alert_On_Trigger being True; set it to False if you prefer a softer halt.
- Downstream nodes still run after Block Execution — ensure your ComfyUI supports ExecutionBlocker; otherwise use Cancel Prompt.
- Ordering issues (node not running when expected) — connect a dependency to Run_After from the node you want this to follow.
