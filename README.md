<p align="center"><img src=".claude-plugin/icon.png" alt="Griffin31" width="96"></p>

# Griffin31 plugin

See, prove and fix your Microsoft 365 security from your AI assistant. This plugin connects Claude, ChatGPT, Codex or Microsoft 365 Copilot Cowork to your [Griffin31](https://www.griffin31.com) account: it shows where the tenant stands, picks what to fix first, and walks you through each fix in the Microsoft admin portals.

## What you can do

- **Get started:** your score, where to begin (fix-first items, quick wins, stories and threats) and a plan for the open recommendations, with their risk, effort and the related checks to fix together.
- **Remediate:** apply one approved change at a time in the portals you're signed in to, and record each one in a Griffin31 case.

## What the plugin changes

- **In your Griffin31 account:** the tools read your score, recommendations, stories, threats and cases. One tool, `upsert_case`, writes: it opens, updates and closes cases (owner, status, outcome and comments) to track the work. Starting a story or threat opens a case for it and one for each of its recommendations that need action, assigned to you. It needs write access to cases; without it, your assistant gives the record in the chat instead. Where your assistant can send files, a second tool, `attach_comment_images`, adds the screenshots you pick to a comment of an open case.
- **In the Microsoft 365 tenant:** the Griffin31 tools change nothing. The Remediate skill guides changes in the admin portals you're signed in to, one at a time, and every one is a change you approve.

Every platform gets the same two skills and the same Griffin31 tools. You sign in with your Microsoft account; no token is needed.

## Claude

### Connector or plugin

Use one of the two, never both:

- **The Griffin31 connector**, from the Claude connectors directory. It brings the tools and the two skills. This is the default.
- **This plugin**, when your organization has no skills from connectors. It brings the same tools and the same two skills.

### Install

In Claude Code:

```bash
claude plugin marketplace add griffin31-public/claude-plugins
```

```bash
claude plugin install griffin31@griffin31-plugins
```

Then start a new session, run `/mcp`, choose `griffin31` and sign in with your Microsoft account.

In Claude, install the plugin, open its Connectors tab, connect Griffin31 and sign in with your Microsoft account.

You can start a skill directly with `/griffin31:get-started` or `/griffin31:remediate MS-ENT-31`.

## ChatGPT and Codex

Add Griffin31 from the plugin directory, connect it and sign in with your Microsoft account.

Download the package: [griffin31-chatgpt.zip](https://github.com/griffin31-public/claude-plugins/releases/latest/download/griffin31-chatgpt.zip).

## Microsoft 365 Copilot Cowork

Download the package: [griffin31-cowork.zip](https://github.com/griffin31-public/claude-plugins/releases/latest/download/griffin31-cowork.zip).

- **For yourself:** in Cowork, open **Plugins**, select **Add** > **Upload** and choose `griffin31-cowork.zip`. Keep it shared with **Only you** while you test.
- **For your organization:** a Microsoft 365 admin uploads the same ZIP in the **Microsoft 365 admin center** > **Manage apps** > **Upload custom app**, then chooses who gets it.

When you first use it, connect Griffin31 and sign in with your Microsoft account. Cowork registers its own sign-in with Griffin31, so there's nothing to set up. Start a new task after you connect: a task opened before the connection can fail.

## Try it

- "Where does this tenant stand, and what should I fix first?"
- "Show me the quick wins."
- "Plan the open recommendations in the story we need to close this quarter."
- "Fix MS-ENT-31."

## Troubleshooting

- **Griffin31 tools fail with an authorization error:** the sign-in is missing or has ended. Sign in again: in Claude Code run `/mcp` and choose `griffin31`; in Claude, connect Griffin31 again on the plugin's Connectors tab; in ChatGPT, Codex or Cowork, reconnect the Griffin31 plugin.
- **No Griffin31 tools at all:** check that the Griffin31 plugin is on and connected. In Claude Code, run `/mcp`.
- **Every Griffin31 tool or skill shows twice in Claude:** the connector and the plugin are both on. Keep one.
- **Some recommendations show as blocked or missing:** Griffin31 can't assess what it lacks permissions or licences for. The start of every session says which; the dashboard shows how to grant them.
- **A fix doesn't show as passed:** results change only with the next scan. Check the last scan time in the dashboard.
- **Remediate stops before a change:** the browser is signed in to a different tenant than the Griffin31 account, or the portal doesn't match the steps. Sign in to the right tenant, or tell support what differs.

## Build the packages

The Claude plugin is this repository as it is; it needs no build. The ChatGPT/Codex and Cowork packages are built from it with [mise](https://mise.jdx.dev):

```bash
mise run build
```

This writes `dist/griffin31-chatgpt-<version>.zip` and `dist/griffin31-cowork-<version>.zip` and checks each manifest against its schema. `mise run build:chatgpt` and `mise run build:cowork` build one, and `mise run clean` removes `dist/`.

- **One source:** both packages take the skills from `skills/`, and the name and version from `.claude-plugin/plugin.json`. To release, change the version there only.
- **Releases:** each push to `main` builds both packages and attaches them to a draft release `v<version>`, each with and without the version in its name, with notes from the merged pull requests. Publish the draft to release it. Once `v<version>` is published, the next draft waits for a new version.
- **Per-platform files:** `packaging/chatgpt/` (listing details and the OAuth sign-in) and `packaging/cowork/` (the Microsoft 365 app manifest and its icons).
- **Sign-in text:** the skills tell Claude users how to connect. The build replaces that sentence with each platform's own.

To publish:

- **ChatGPT and Codex:** upload the ZIP in the OpenAI Platform plugin submission. Category, review test cases, reviewer credentials, domain verification and the demo recording are set there.
- **Copilot Cowork:** upload the ZIP as described above, or submit it to the Microsoft 365 App Store through [Partner Center](https://partner.microsoft.com).

## Support

- Support: [griffin31.com/contact](https://www.griffin31.com/contact/) or [support@griffin31.ai](mailto:support@griffin31.ai)
- Documentation: [kb.griffin31.com](https://kb.griffin31.com)
- Privacy policy: [griffin31.com/privacy-policy](https://www.griffin31.com/privacy-policy/)
- Terms of service: [griffin31.com/terms](https://www.griffin31.com/terms/)
- Trust Center: [kb.griffin31.com/trust-center](https://kb.griffin31.com/trust-center/)
- To report a vulnerability, follow the [security policy](https://github.com/griffin31-public/.github/blob/main/SECURITY.md).
