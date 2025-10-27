# Run Agents Team

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a coordinated multi-agent conversation using one or more Agent configurations. Supports three team orchestration styles (Cycle, Smart, Manage) and can optionally return a concise summary of the discussion. Returns the full message transcript (markdown-formatted) and a summary.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/RunAgentsTeam.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after creating one or more agents with 'Create Agent'. Connect agent_1 (required) and optionally chain agent_2 … agent_31. Choose a team_type to control how turns are selected, provide a task, and set message/timeout limits. The node sends the team setup and task to the Agents service, runs the conversation, and outputs the transcript and an optional summary for downstream display or further processing.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| agent_1| True| AGENT | Primary team member. Provide an AGENT configuration (from Create Agent). You can run with just one agent if desired. | AGENT from 'Create Agent' (e.g., GPT-4o with WebSearcher tool) |
| agent_2| False| AGENT | Optional team member. Becomes available after agent_1 is connected. | AGENT from 'Create Agent' (e.g., a Data Analyst agent) |
| agent_3| False| AGENT | Optional team member. Becomes available after agent_2 is connected. | AGENT from 'Create Agent' |
| agent_4| False| AGENT | Optional team member. Becomes available after agent_3 is connected. | AGENT from 'Create Agent' |
| agent_5| False| AGENT | Optional team member. Becomes available after agent_4 is connected. | AGENT from 'Create Agent' |
| agent_6| False| AGENT | Optional team member. Becomes available after agent_5 is connected. | AGENT from 'Create Agent' |
| agent_7| False| AGENT | Optional team member. Becomes available after agent_6 is connected. | AGENT from 'Create Agent' |
| agent_8| False| AGENT | Optional team member. Becomes available after agent_7 is connected. | AGENT from 'Create Agent' |
| agent_9| False| AGENT | Optional team member. Becomes available after agent_8 is connected. | AGENT from 'Create Agent' |
| agent_10| False| AGENT | Optional team member. Becomes available after agent_9 is connected. | AGENT from 'Create Agent' |
| agent_11| False| AGENT | Optional team member. Becomes available after agent_10 is connected. | AGENT from 'Create Agent' |
| agent_12| False| AGENT | Optional team member. Becomes available after agent_11 is connected. | AGENT from 'Create Agent' |
| agent_13| False| AGENT | Optional team member. Becomes available after agent_12 is connected. | AGENT from 'Create Agent' |
| agent_14| False| AGENT | Optional team member. Becomes available after agent_13 is connected. | AGENT from 'Create Agent' |
| agent_15| False| AGENT | Optional team member. Becomes available after agent_14 is connected. | AGENT from 'Create Agent' |
| agent_16| False| AGENT | Optional team member. Becomes available after agent_15 is connected. | AGENT from 'Create Agent' |
| agent_17| False| AGENT | Optional team member. Becomes available after agent_16 is connected. | AGENT from 'Create Agent' |
| agent_18| False| AGENT | Optional team member. Becomes available after agent_17 is connected. | AGENT from 'Create Agent' |
| agent_19| False| AGENT | Optional team member. Becomes available after agent_18 is connected. | AGENT from 'Create Agent' |
| agent_20| False| AGENT | Optional team member. Becomes available after agent_19 is connected. | AGENT from 'Create Agent' |
| agent_21| False| AGENT | Optional team member. Becomes available after agent_20 is connected. | AGENT from 'Create Agent' |
| agent_22| False| AGENT | Optional team member. Becomes available after agent_21 is connected. | AGENT from 'Create Agent' |
| agent_23| False| AGENT | Optional team member. Becomes available after agent_22 is connected. | AGENT from 'Create Agent' |
| agent_24| False| AGENT | Optional team member. Becomes available after agent_23 is connected. | AGENT from 'Create Agent' |
| agent_25| False| AGENT | Optional team member. Becomes available after agent_24 is connected. | AGENT from 'Create Agent' |
| agent_26| False| AGENT | Optional team member. Becomes available after agent_25 is connected. | AGENT from 'Create Agent' |
| agent_27| False| AGENT | Optional team member. Becomes available after agent_26 is connected. | AGENT from 'Create Agent' |
| agent_28| False| AGENT | Optional team member. Becomes available after agent_27 is connected. | AGENT from 'Create Agent' |
| agent_29| False| AGENT | Optional team member. Becomes available after agent_28 is connected. | AGENT from 'Create Agent' |
| agent_30| False| AGENT | Optional team member. Becomes available after agent_29 is connected. | AGENT from 'Create Agent' |
| agent_31| False| AGENT | Optional team member. Becomes available after agent_30 is connected. | AGENT from 'Create Agent' |
| team_type| True| STRING | Conversation orchestration style. Options: Cycle (round-robin), Smart (LLM selects next speaker from context), Manage (orchestrator manages flow). | Cycle |
| task| True| STRING | The task or objective for the agent team to solve. | Research the latest climate policy updates in the EU and summarize key points. |
| summarize| True| BOOLEAN | If true, returns a concise summary of the multi-agent discussion focused on the task. | True |
| max_messages| True| INT | Maximum number of messages the team may produce. 0 means no limit. | 20 |
| max_timeout| True| INT | Maximum execution time in seconds for the conversation. | 300 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| messages| STRING | Full transcript of the conversation, formatted as markdown. | ```markdown
Agent_1: ...
Agent_2: ...
``` |
| summary| STRING | Short, condensed answer to the task (if summarization is enabled). May be empty if summarization is disabled. | A 5-bullet summary of the team’s findings and recommendation. |

## Important Notes
- The node requires at least one AGENT (agent_1). You may run with a single agent or add up to 31 agents total.
- team_type behaviors: Cycle = round-robin speaking order; Smart = next speaker chosen by an LLM using context; Manage = orchestrator-managed flow.
- max_messages set to 0 removes the message cap; consider using max_timeout to avoid excessively long runs.
- The returned 'messages' output is markdown-formatted as a single string. Downstream nodes should treat it as display-ready text.
- If summarize is false, the 'summary' output may be blank or minimal depending on the service response.
- This node communicates with the Agents service; ensure that service configuration and connectivity are available in your environment.

## Troubleshooting
- Request failed or non-200 response: Verify Agents service is reachable and configured, then retry. Check any error detail returned.
- Timeouts: Increase max_timeout or reduce max_messages/task complexity to avoid exceeding execution time.
- Empty or missing summary: Enable 'summarize' or adjust the task so a concise conclusion can be produced.
- Unexpected conversation length: Set a finite max_messages and/or refine agent prompts to drive concise collaboration.
- Model/tool availability errors: Ensure the individual agents (from 'Create Agent') reference supported models and tools in your environment.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../images/assets/Agents/RunAgentsTeam/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

