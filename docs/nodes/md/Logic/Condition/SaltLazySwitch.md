# Lazy Switch

Routes one of two inputs based on a boolean switch, with lazy evaluation. Only the selected branch is requested/computed, which can save time and resources when upstream nodes are expensive. The node is type-agnostic (wildcard) and passes through the value from the chosen branch unchanged.

![Preview](../../images/Logic/Condition/SaltLazySwitch.png)

## Usage

Use this node to choose between two alternative values or processing paths at runtime. Connect heavy or optional computations to on_true/on_false; the node will only trigger the branch that matches the boolean switch. Typical in control flows where you want to skip unnecessary computations based on conditions.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| switch| True| BOOLEAN | If true, outputs on_true; if false, outputs on_false. | True |
| on_false| True| WILDCARD (lazy) | Value to output when switch is false. Marked lazy: it is only requested if switch is false. | An IMAGE, STRING, or any supported type (e.g., an image tensor). |
| on_true| True| WILDCARD (lazy) | Value to output when switch is true. Marked lazy: it is only requested if switch is true. | An IMAGE, STRING, or any supported type (e.g., an image tensor). |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| value| WILDCARD | The selected input value (on_true or on_false), passed through unchanged. Type matches the chosen input. | If switch=true and on_true is an IMAGE, outputs that IMAGE. |

## Important Notes
- Both on_true and on_false should be of a type compatible with downstream consumers; the node does not auto-cast types.
- Lazy evaluation means only the needed branch is computed. If a branch is not selected, it may never be executed or requested.
- If the selected branch is not connected, the system will request that specific input (due to lazy behavior) and output may be None if not provided.
- This node is part of the SALT/Logic category and supports wildcard pass-through typing.

## Troubleshooting
- Selected output is None: Ensure the selected branch (on_true when switch=true, on_false when switch=false) is connected and producing a value.
- Type mismatch errors downstream: Ensure both branches provide values of the same or a compatible type expected by downstream nodes.
- Unexpected branch chosen: Verify the switch boolean value at runtime and confirm any upstream logic feeding it.
- Performance not improving: Confirm that heavy computations reside exclusively in the non-selected branch for the given condition; only the chosen branch will run.
