<p align="center"><img src=".claude-plugin/icon.png" alt="Griffin31" width="96"></p>

# Griffin31 for Claude

See, prove and fix your Microsoft 365 security from Claude. This plugin connects Claude to your [Griffin31](https://www.griffin31.com) account: it shows where the tenant stands, picks what to fix first, and walks you through each fix in the Microsoft admin portals.

## What you can do

- **Get started:** your score, where to begin (fix-first items, quick wins, stories and threats) and a plan for the open recommendations, with their risk, effort and the related checks to fix together.
- **Remediate:** apply one approved change at a time in the portals you're signed in to, and record each one in a Griffin31 case.

## What the plugin changes

- **In your Griffin31 account:** the tools read your score, recommendations, stories, threats and cases. One tool, `upsert_case`, writes: it opens, updates and closes cases (owner, status, outcome and comments) to track the work. Starting a story or threat opens a case for it and one for each of its recommendations that need action, assigned to you. It needs write access to cases; without it, your assistant gives the record in the chat instead.
- **In the Microsoft 365 tenant:** the Griffin31 tools change nothing. The Remediate skill guides changes in the admin portals you're signed in to, one at a time, and every one is a change you approve.

## Connector or plugin

Use one of the two, never both:

- **The Griffin31 connector**, from the Claude connectors directory. It brings the tools and the two skills. This is the default.
- **This plugin**, when your organization has no skills from connectors. It brings the same tools and the same two skills.

## Install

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

## Troubleshooting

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
