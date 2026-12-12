# BrewPage for Claude

Turn a page, a Markdown note or a small static site from your conversation into an
HTTPS link on [BrewPage](https://brewpage.app). Later you can read, update or delete
it the same way. You can publish without an account.

The plugin has two parts: one skill written in Markdown and a connection to the
BrewPage MCP server at `https://brewpage.app/mcp`. It contains no scripts, hooks or
local programs. If the server is not connected, the skill asks you to connect it.

## Use it

Ask Claude in your own words:

- "Publish this report on BrewPage as an unlisted page and give me the link."
- "Put these meeting notes on BrewPage as Markdown, with the password I give you."
- "Read https://brewpage.app/... and summarize it."
- "Update my BrewPage page: change the date to Friday. Here is its management link."
- "Delete that BrewPage page."

Claude answers with the link, who can open it and when it expires. An unlisted page
opens for anyone who has the link. A public page is also listed in the BrewPage
gallery and can appear in search engines.

## Connect

- **Claude Code:** run `/mcp`, choose `brewpage` and check that it is connected.
- **Claude apps:** open the plugin and connect BrewPage under **Connectors**.

Sign-in is optional. Sign in from the same place if you want your pages in your
BrewPage account.

## Keep your management link

When you publish without an account, BrewPage returns an owner token and a private
management link. Anyone who has either one can change or delete the page. Save them
and share only the ordinary link.

## Data

- **Sent:** the content you ask to publish, the options you choose, the links you ask
  to read, and your proof of ownership when you change a page. It goes only to
  `brewpage.app`, over HTTPS.
- **When:** when your Claude app connects the server and when Claude calls a BrewPage
  tool for your request.
- **Stored by the plugin:** nothing.

Do not publish passwords, access keys or personal data of other people. Details:
[privacy policy of this plugin](PRIVACY.md).

## If something does not work

| What you see | What to do |
| --- | --- |
| Claude says BrewPage is not connected | Connect it as described above, then ask again |
| Claude asks for proof of ownership | Give it the management link of that page, or sign in to the account that owns it |
| A link no longer opens | The page was deleted or its lifetime ended. Publish it again. |
| A page is refused | Read the reason in the answer. Current limits: [brewpage.app/help](https://brewpage.app/help) |

The BrewPage server also has tools for saved visitor entries, custom domains and
account settings. This skill does not cover them.

Support and security reports: [info@brewpage.app](mailto:info@brewpage.app) ·
[Help](https://brewpage.app/help) · [Terms](https://brewpage.app/terms) ·
[MIT license](LICENSE)
