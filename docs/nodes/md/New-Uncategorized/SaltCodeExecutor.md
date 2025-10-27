# Code Executor

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Executes custom Python code against a single input in a restricted, safe environment. Captures stdout/stderr into an execution log and returns the code’s result along with a success flag. Supports any input/output type and includes validation to block dangerous patterns.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltCodeExecutor.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need quick, custom transformations or checks on a single piece of data without creating a dedicated node. Write Python that references the variable `input_data`, return your computed value, and connect this node wherever ad-hoc logic is needed in a workflow.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| python_code| True| STRING | Python code to execute. Must reference `input_data` to access the provided input. Return the value you want as the result; alternatively, you can set a variable named `result` or `output`. | # Access input_data and double it result = input_data * 2 return result |
| timeout_seconds| True| FLOAT | Desired maximum execution time for the code. Keep your code lightweight and non-blocking. | 10.0 |
| input_data| False| * | Optional input value passed into your code as `input_data`. Can be any type. | 5 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| result| * | The value produced by your code. Can be any type depending on your logic. | 10 |
| execution_log| STRING | Combined log including captured stdout/stderr and a completion message to help with debugging. | Execution completed successfully \| Output: processed successfully |
| success| BOOLEAN | Indicates whether the code executed without errors. | True |

## Important Notes
- Code runs in a restricted environment: dangerous operations (e.g., importing os/sys/subprocess, using exec/eval/open) are blocked.
- Your code should return a value. If no explicit return is provided, the node attempts to use a variable named `result` or `output`, otherwise it may fall back to the last expression value.
- Standard utility variables are available: `input_data` and `logger`. A limited set of safe built-ins and common modules (e.g., json, math, random, datetime) are accessible.
- Execution log will include anything printed (stdout) and warnings/errors (stderr) produced during your code’s run.
- Keep code short and non-blocking. Long or blocking operations are discouraged.

## Troubleshooting
- Invalid Python code: If validation fails (syntax error or blocked patterns), the node returns success=false with an 'Invalid Python code' message. Remove restricted imports (e.g., os, sys, subprocess) and prohibited functions (exec, eval, open).
- Runtime errors: If your code raises an exception, success=false and 'Execution error: ...' is returned. Check execution_log for details and adjust your code.
- No result returned: Ensure your code ends with `return <value>` or sets `result` (or `output`). Without either, the result may be None or not what you expect.
- Unexpected output type: Remember the result can be any type. Ensure downstream nodes can accept the type you return.
- Excessive prints or warnings: These will appear in execution_log. Remove or reduce prints to keep logs concise.
