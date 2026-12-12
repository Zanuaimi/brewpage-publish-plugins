# BrewPage for Claude

Turn a page, a Markdown note or a small static site from your conversation into an
HTTPS link on [BrewPage](https://brewpage.app). Later you can read, update or delete
it the same way. Without a BrewPage account a page is link-only: anyone who has the
link can open it, and it is not listed anywhere.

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

Claude answers with the link, who can open it and when it expires.

- **Without a BrewPage account** every page is link-only, even if you ask for a public
  one. Claude tells you so.
- **Signed in to BrewPage** you can ask for a public page. It is listed in the BrewPage
  gallery and can appear in search engines.

## Connect

- **Claude Code:** open the list of MCP servers, choose `brewpage` and check that it is connected.
- **Claude apps:** open the plugin and connect BrewPage under **Connectors**.

Sign-in is optional. Sign in from the same place if you want your pages in your
BrewPage account, or a page listed publicly.

## What the server's tools can do

The BrewPage server has 13 tools. Changing or deleting something takes your connected
BrewPage account, or the owner token or management link of that page. No tool
takes payments.

| Tool | What it does |
| --- | --- |
| `publish` | **Puts content online:** sends a page, site, file from a web address, JSON or key-value data to brewpage.app and returns its link. A page can carry server code. Also makes one-time secret links. |
| `update_publication` | **Changes a page online:** replaces its content at the same link, including its server code |
| `publication_settings` | **Changes access and settings:** password, public listing, a move to a new private or public address, a new link, a new management link, reader access, title, tags, lifetime, comments, saved visitor data and server code |
| `delete_publication` | **Deletes** a page, site, file, data store, one key or a secret link for good |
| `write_page_data` | **Saves** entries in a page's visitor data list. Visitors of the page see them if the list is shared. |
| `delete_page_data` | **Deletes** saved visitor entries or uploaded files for good |
| `domains` | **Adds, attaches, detaches or removes** your own domain, so a page opens at that address |
| `account` | Shows the sign-in status. **Changes access:** creates, renames and revokes BrewPage access tokens, and adds pages to your account or removes them from it |
| `notifications` | Reads your BrewPage notices. **Changes** which notices you get and marks them read |
| `read_publication` | Reads a page, its settings or its statistics |
| `list_publications` | Lists your pages, or searches the public gallery |
| `read_page_data` | Reads what visitors saved on your page |
| `get_guide` | Returns BrewPage documentation |

The skill in this plugin uses `publish`, `read_publication`, `update_publication`,
`publication_settings`, `delete_publication` and `list_publications`. The other tools
are there when you ask for them.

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
[privacy policy of this plugin](https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/claude-directory/PRIVACY.md).

## If something does not work

| What you see | What to do |
| --- | --- |
| Claude says BrewPage is not connected | Connect it as described above, then ask again |
| Claude asks for proof of ownership | Give it the management link of that page, or sign in to the account that owns it |
| A link no longer opens | The page was deleted or its lifetime ended. Publish it again. |
| A page is refused | Read the reason in the answer. Current limits: [brewpage.app/help](https://brewpage.app/help) |

Support and security reports: [info@brewpage.app](mailto:info@brewpage.app) ·
[Help](https://brewpage.app/help) · [Terms](https://brewpage.app/terms) ·
Open source under the MIT terms.

## Privacy policy

The [privacy policy of this plugin](https://github.com/kochetkov-ma/brewpage-publish-plugins/blob/main/claude-directory/PRIVACY.md)
says what is sent to BrewPage, what is stored and for how long, and how to delete it.
The [BrewPage privacy policy](https://brewpage.app/privacy) covers the hosting service
itself. Privacy questions and deletion requests:
[info@brewpage.app](mailto:info@brewpage.app).
