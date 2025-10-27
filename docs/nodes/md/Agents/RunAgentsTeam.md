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
<tr><td style="word-wrap: break-word;">agent_1</td><td>True</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Primary team member. Provide an AGENT configuration (from Create Agent). You can run with just one agent if desired.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent' (e.g., GPT-4o with WebSearcher tool)</td></tr>
<tr><td style="word-wrap: break-word;">agent_2</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_1 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent' (e.g., a Data Analyst agent)</td></tr>
<tr><td style="word-wrap: break-word;">agent_3</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_2 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_4</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_3 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_5</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_4 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_6</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_5 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_7</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_6 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_8</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_7 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_9</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_8 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_10</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_9 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_11</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_10 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_12</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_11 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_13</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_12 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_14</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_13 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_15</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_14 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_16</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_15 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_17</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_16 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_18</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_17 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_19</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_18 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_20</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_19 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_21</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_20 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_22</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_21 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_23</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_22 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_24</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_23 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_25</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_24 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_26</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_25 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_27</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_26 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_28</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_27 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_29</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_28 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_30</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_29 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">agent_31</td><td>False</td><td style="word-wrap: break-word;">AGENT</td><td style="word-wrap: break-word;">Optional team member. Becomes available after agent_30 is connected.</td><td style="word-wrap: break-word;">AGENT from 'Create Agent'</td></tr>
<tr><td style="word-wrap: break-word;">team_type</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Conversation orchestration style. Options: Cycle (round-robin), Smart (LLM selects next speaker from context), Manage (orchestrator manages flow).</td><td style="word-wrap: break-word;">Cycle</td></tr>
<tr><td style="word-wrap: break-word;">task</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The task or objective for the agent team to solve.</td><td style="word-wrap: break-word;">Research the latest climate policy updates in the EU and summarize key points.</td></tr>
<tr><td style="word-wrap: break-word;">summarize</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, returns a concise summary of the multi-agent discussion focused on the task.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">max_messages</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of messages the team may produce. 0 means no limit.</td><td style="word-wrap: break-word;">20</td></tr>
<tr><td style="word-wrap: break-word;">max_timeout</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum execution time in seconds for the conversation.</td><td style="word-wrap: break-word;">300</td></tr>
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
<tr><td style="word-wrap: break-word;">messages</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Full transcript of the conversation, formatted as markdown.</td><td style="word-wrap: break-word;">```markdown Agent_1: ... Agent_2: ... ```</td></tr>
<tr><td style="word-wrap: break-word;">summary</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Short, condensed answer to the task (if summarization is enabled). May be empty if summarization is disabled.</td><td style="word-wrap: break-word;">A 5-bullet summary of the team’s findings and recommendation.</td></tr>
</tbody>
</table>
</div>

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

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Agents/RunAgentsTeam/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>

