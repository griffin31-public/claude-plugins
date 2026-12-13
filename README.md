<p align="center"><img src=".claude-plugin/icon.png" alt="Griffin31" width="96"></p>

# Griffin31 for Claude, Codex and Copilot

See, prove and fix your Microsoft 365 security from your assistant. This plugin connects your assistant to your [Griffin31](https://www.griffin31.com) account: it shows where the tenant stands, picks what to fix first, and walks you through each fix in the Microsoft admin portals.

## What you can do

- **Get started:** your score, where to begin (fix-first items, quick wins, stories and threats) and a plan for the open recommendations, with their risk, effort and the related checks to fix together.
- **Remediate:** apply one approved change at a time in the portals you're signed in to, with a record in the Griffin31 case or in chat.

Griffin31 can read assessments and, with write permission and confirmation, manage cases. Microsoft 365 portal changes require separate approval for each change. Without browser control, use the guided walkthrough.

## Codex and GitHub Copilot CLI

Both clients can use the root Agent Plugins package. The MCP client handles OAuth discovery at the HTTPS endpoint. Sign in to Griffin31 when prompted. Grant read scopes for assessment and cases:write only for case management.

To test this branch in Codex, run:

```bash
codex plugin marketplace add griffin31-public/claude-plugins --ref codex/portable-plugin
```

Select Griffin31 in the plugin directory and install it. After merge, omit the ref to track the default branch.

For GitHub Copilot CLI, after this version reaches the default branch:

```bash
copilot plugin install griffin31-public/claude-plugins
```

## Microsoft 365 Copilot Cowork

From the repository root, run the build with [uv](https://docs.astral.sh/uv/). The script declares Python 3.9 or later and uses only the standard library. On macOS and Linux you can also run `./build.py` directly.

```bash
uv run build.py
```

The dist folder contains the portable ZIP and a Microsoft 365 skills-only ZIP. Use the latter only where Griffin31 tools are already available. For a package that includes the remote MCP connector, [register dynamic OAuth in Microsoft Developer Portal](https://learn.microsoft.com/en-us/plugins/configure-plugin-mcp-servers) and run:

```bash
uv run build.py --dcr-reference "YOUR_MICROSOFT_DCR_REFERENCE_ID"
```

Pass only the configuration reference, never a secret. The connected ZIP uses dynamic tool discovery. Validate the ZIP in Developer Portal and test in a tenant supporting manifest 1.30, agentSkills and the chosen connector authentication. Use one Microsoft variant at a time. Both use the same app ID. For upgrades increase the version in plugin.json. If updating an existing app, use its registered ID in microsoft365/manifest.json.

All builds use the same two skill files. Test with "Where does this tenant stand?" and verify the account before requesting any change. The portable ZIP targets direct client use, not public directory submission.

## Claude connector or plugin

Use one of the two, never both:

- **The Griffin31 connector**, from the Claude connectors directory. It brings the tools and the two skills. This is the default.
- **This plugin**, when your organization has no skills from connectors. It brings the same tools and the same two skills.

## Install in Claude

In Claude Code:

```bash
claude plugin marketplace add griffin31-public/claude-plugins
```

```bash
claude plugin install griffin31@griffin31-plugins
```

Then start a new session, run `/mcp`, choose `griffin31` and sign in with your Microsoft account. No token is needed.

In Claude, install the plugin, open its Connectors tab, connect Griffin31 and sign in with your Microsoft account.

## Try it

- "Where does this tenant stand, and what should I fix first?"
- "Show me the quick wins."
- "Plan the open recommendations in the story we need to close this quarter."
- "Fix MS-ENT-31."

You can also start a skill directly with `/griffin31:get-started` or `/griffin31:remediate MS-ENT-31`.

## Claude troubleshooting

- **Griffin31 tools fail with an authorization error:** the sign-in is missing or has ended. In Claude Code run `/mcp`, choose `griffin31` and sign in again; in Claude, connect Griffin31 again on the plugin's Connectors tab.
- **No Griffin31 tools at all:** run `/mcp` and check that the `griffin31` server is connected.
- **Every Griffin31 tool or skill shows twice:** the connector and the plugin are both on. Keep one.
- **Some recommendations show as blocked or missing:** Griffin31 can't assess what it lacks permissions or licences for. The start of every session says which; the dashboard shows how to grant them.
- **A fix doesn't show as passed:** results change only with the next scan. Check the last scan time in the dashboard.
- **Remediate stops before a change:** the browser is signed in to a different tenant than the Griffin31 account, or the portal doesn't match the steps. Sign in to the right tenant, or tell support what differs.

## Support

- Support: [griffin31.com/contact](https://www.griffin31.com/contact/) or [support@griffin31.ai](mailto:support@griffin31.ai)
- Documentation: [kb.griffin31.com](https://kb.griffin31.com)
- Privacy policy: [griffin31.com/privacy-policy](https://www.griffin31.com/privacy-policy/)
- Terms of service: [griffin31.com/terms](https://www.griffin31.com/terms/)
- Trust Center: [kb.griffin31.com/trust-center](https://kb.griffin31.com/trust-center/)
- To report a vulnerability, follow the [security policy](https://github.com/griffin31-public/.github/blob/main/SECURITY.md).
