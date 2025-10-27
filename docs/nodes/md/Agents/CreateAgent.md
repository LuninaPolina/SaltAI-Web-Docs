# Create Agent

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a reusable Agent configuration object. You specify the LLM model, which external tools the agent can use, a short role description, and a detailed system prompt. The node does not run any inference itself; it prepares an AGENT object for downstream nodes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/CreateAgent.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to define one or more agents before orchestrating multi-agent interactions. Typically, you will connect the AGENT output to nodes like 'Run Agents Team' to execute a task with single or multiple agents. Configure the model, enable required tools, set a concise role (used for selection in teams), and a detailed system prompt to shape the agent’s behavior.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| STRING (choice) | Select the LLM model the agent will use for inference. | gpt-4o |
| tools| True| MULTICOMBO | Enable external tools the agent can access. Provide a mapping of tool names to booleans. | {'WebScraper': True, 'Calculator': False} |
| role| True| STRING | Short description of the agent’s role. It is prepended to the system prompt and may be used by teams to choose the best agent for a task. | Research-focused assistant skilled at web browsing and summarization. |
| system_prompt| True| STRING | Detailed system prompt defining the agent’s personality, domain, and behavior guidelines. | You are a precise research assistant. Cite sources, verify claims, and be concise. |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| agent| AGENT | An agent configuration object to be consumed by other nodes (e.g., team orchestration or execution nodes). | {'model': 'gpt-4o', 'tools': {'WebScraper': True, 'Calculator': False}, 'role': 'Research-focused assistant', 'system_prompt': 'You are a precise research assistant...'} |

## Important Notes
- This node only creates an agent configuration; it does not perform inference or call tools.
- The tools input is a multiselect mapping: set tools you want enabled to true.
- The role is prepended to the system prompt and can be used by multi-agent teams to select suitable participants.
- Connect the AGENT output to downstream nodes (e.g., Run Agents Team) to execute tasks.

## Troubleshooting
- If the model list or tool options don’t appear as expected, ensure your environment supports the intended models/tools and refresh the workflow UI.
- If a downstream node does not accept the AGENT output, verify the connection type and that you are connecting the 'agent' output to an input expecting 'AGENT'.
- If agent behavior is not as intended, refine the role and system prompt—keep the role concise and use the system prompt for detailed guidance.
