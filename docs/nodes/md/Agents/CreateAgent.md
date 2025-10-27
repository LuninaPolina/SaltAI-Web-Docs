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

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">model</td><td>True</td><td style="word-wrap: break-word;">STRING (choice)</td><td style="word-wrap: break-word;">Select the LLM model the agent will use for inference.</td><td style="word-wrap: break-word;">gpt-4o</td></tr>
<tr><td style="word-wrap: break-word;">tools</td><td>True</td><td style="word-wrap: break-word;">MULTICOMBO</td><td style="word-wrap: break-word;">Enable external tools the agent can access. Provide a mapping of tool names to booleans.</td><td style="word-wrap: break-word;">{'WebScraper': True, 'Calculator': False}</td></tr>
<tr><td style="word-wrap: break-word;">role</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Short description of the agent’s role. It is prepended to the system prompt and may be used by teams to choose the best agent for a task.</td><td style="word-wrap: break-word;">Research-focused assistant skilled at web browsing and summarization.</td></tr>
<tr><td style="word-wrap: break-word;">system_prompt</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Detailed system prompt defining the agent’s personality, domain, and behavior guidelines.</td><td style="word-wrap: break-word;">You are a precise research assistant. Cite sources, verify claims, and be concise.</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">agent</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">An agent configuration object to be consumed by other nodes (e.g., team orchestration or execution nodes).</td><td style="word-wrap: break-word;">{'model': 'gpt-4o', 'tools': {'WebScraper': True, 'Calculator': False}, 'role': 'Research-focused assistant', 'system_prompt': 'You are a precise research assistant...'}</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node only creates an agent configuration; it does not perform inference or call tools.
- The tools input is a multiselect mapping: set tools you want enabled to true.
- The role is prepended to the system prompt and can be used by multi-agent teams to select suitable participants.
- Connect the AGENT output to downstream nodes (e.g., Run Agents Team) to execute tasks.

## Troubleshooting
- If the model list or tool options don’t appear as expected, ensure your environment supports the intended models/tools and refresh the workflow UI.
- If a downstream node does not accept the AGENT output, verify the connection type and that you are connecting the 'agent' output to an input expecting 'AGENT'.
- If agent behavior is not as intended, refine the role and system prompt—keep the role concise and use the system prompt for detailed guidance.
