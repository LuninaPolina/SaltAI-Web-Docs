# Slack Writer

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Sends a message to Slack using a bot token. Supports plain text or rich Block Kit messages, optional custom bot icon, posting to channels, DMs (by user ID), and replying within threads. Validates Block Kit JSON and provides a text fallback for clients that can’t render blocks.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Outputs/Writers/SlackWriter.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to post updates, alerts, or rich interactive messages to Slack from your workflow. Provide a Slack bot token and a destination (channel name/ID or user ID). For rich content, supply Block Kit JSON; otherwise, use the plain text message. Use thread_timestamp to reply in an existing thread.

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
<tr><td style="word-wrap: break-word;">slack_token</td><td>True</td><td style="word-wrap: break-word;">PASSWORD</td><td style="word-wrap: break-word;">Slack Bot OAuth token used to authenticate API calls.</td><td style="word-wrap: break-word;">xoxb-1234567890-ABCDEFGHIJKL</td></tr>
<tr><td style="word-wrap: break-word;">channel</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Destination in Slack: a channel name (e.g., #general), a channel ID (e.g., C05NNPR6A42), or a user ID (e.g., U031AFC238B for DM). User IDs are auto-resolved to a DM channel.</td><td style="word-wrap: break-word;">#general</td></tr>
<tr><td style="word-wrap: break-word;">icon_emoji</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Emoji to use as the bot icon. Requires chat:write.customize scope. Ignored if empty or if icon_url is used by Slack’s precedence.</td><td style="word-wrap: break-word;">:robot_face:</td></tr>
<tr><td style="word-wrap: break-word;">icon_url</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">URL for a custom bot icon (512x512 or smaller). Requires chat:write.customize scope.</td><td style="word-wrap: break-word;">https://example.com/bot.png</td></tr>
<tr><td style="word-wrap: break-word;">thread_timestamp</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Slack message timestamp to reply to within a thread. If provided, the message is posted as a threaded reply.</td><td style="word-wrap: break-word;">1734479286.246919</td></tr>
<tr><td style="word-wrap: break-word;">message</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Plain text content to send. Ignored if block_kit_json is provided.</td><td style="word-wrap: break-word;">Hello, from Salt AI!</td></tr>
<tr><td style="word-wrap: break-word;">block_kit_json</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Block Kit JSON array for rich messages. Must be a JSON array of valid block objects. If provided, overrides the plain text message while auto-generating a text fallback.</td><td style="word-wrap: break-word;">[ { "type": "section", "text": { "type": "mrkdwn", "text": "Hello from Salt AI!" } } ]</td></tr>
<tr><td style="word-wrap: break-word;">timeout</td><td>False</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Slack SDK timeout in seconds (hidden parameter).</td><td style="word-wrap: break-word;">60</td></tr>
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
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The text content Slack acknowledges for the posted message (typically the message’s text).</td><td style="word-wrap: break-word;">Hello, from Salt AI!</td></tr>
<tr><td style="word-wrap: break-word;">response</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Raw Slack API response serialized as a JSON string.</td><td style="word-wrap: break-word;">{"ok":true,"channel":"C05NNPR6A42","ts":"1734479286.246919",...}</td></tr>
<tr><td style="word-wrap: break-word;">thread_timestamp</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The Slack timestamp (ts) of the posted message. Use this to chain thread replies.</td><td style="word-wrap: break-word;">1734479286.246919</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Bot token is required; obtain one from Slack’s quickstart and ensure the bot is installed in the workspace.
- When channel is a user ID starting with U, the node opens a DM and resolves the proper channel ID automatically.
- If both message and block_kit_json are provided, block_kit_json takes precedence and a text fallback is auto-generated from the blocks’ text fields.
- Block Kit input must be a JSON array of blocks. Invalid JSON or wrong structure will raise an error.
- To customize the bot icon via icon_emoji or icon_url, the bot must have the chat:write.customize scope.
- Use thread_timestamp to reply within an existing thread; omit to start a new top-level message.
- Errors returned by Slack (e.g., missing_scope, channel_not_found, not_in_channel, invalid_auth) will cause the node to fail with a helpful message. The token is redacted in error logs.

## Troubleshooting
- Invalid Block-Kit JSON: Ensure the field is valid JSON and is a top-level array of blocks. Validate against Slack’s Block Kit Builder.
- channel_not_found or not_in_channel: Verify the channel exists, the bot is a member, and you’re using the correct name/ID (prefix channel names with # or use the C... ID).
- invalid_auth or missing_scope: Reinstall the app with correct scopes (chat:write, and chat:write.customize if using icon settings) and use a valid bot token.
- DM not sent: When using a user ID (U...), ensure the user is valid and that the app can open DMs in the workspace.
- Thread reply didn’t thread: Confirm thread_timestamp is the exact ts of the parent message as a string.
- Message not posting due to permissions: Make sure the app is added to the target channel and has required scopes.
- Timeouts or network errors: Increase the timeout input, verify network stability, and retry.
