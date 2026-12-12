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
[privacy policy of this plugin](#privacy-policy).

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

Privacy policy of the BrewPage plugin for Claude.

Last updated: 2026-12-12.

This policy covers the `brewpage` plugin in this folder: its skill and the one
server it declares, `https://brewpage.app/mcp`. BrewPage is run by the plugin's
author. The [BrewPage privacy policy](https://brewpage.app/privacy) covers the
hosting service itself.

The plugin is text and configuration. It contains no program, so it collects and
stores nothing by itself. The only server it connects Claude to is BrewPage.

### What is sent to brewpage.app, and when

| When | What is sent |
| --- | --- |
| Your Claude app connects the server. Claude Code does this when a session starts. | A connection request with the name and version of the Claude app |
| You ask to publish or update | The content of the page or site, and the options you chose, such as title, visibility, password and lifetime |
| You ask to publish a file from a public web address | That address. BrewPage downloads the file from it. |
| You ask to read, list, change or delete | The link or identifier, the settings you change, and the proof of ownership when one is needed: the owner token or the management link |
| You sign in to a BrewPage account | Your Claude app sends its BrewPage access token with each call. You sign in on BrewPage's own page; your password does not pass through Claude. |
| You ask the server for something this skill does not cover, such as saved visitor entries, a custom domain or a one-time secret link | What that request needs. The text of a one-time secret is sent to the server, which encrypts it before storing it. |

As with any web request, BrewPage also receives the network address the request
came from. It is your own address in Claude Code on your computer. In the Claude
apps it can be an address of Anthropic.

Everything is sent over HTTPS. The skill tells Claude to send only the material
you chose for the publication. It does not ask Claude for your memory, your other
conversations or files you did not name. The plugin has no analytics or
advertising.

### What comes back

- The link of the publication, its access, its expiry and notices.
- After a publish without an account: an **owner token** and a **private
  management link**. Anyone who has either one can change or delete the
  publication. They appear in your conversation, so keep that conversation
  private and save them in a safe place.
- When you ask for it: the content you read, your list of publications, their
  settings and statistics, and other data of your BrewPage account.

Your conversation, including these results, is handled by Anthropic under its
own privacy policy.

### What BrewPage does with it

BrewPage uses the data to host and show the publication, to let its owner manage
it, and to keep the service safe and working.

- **Published content** is stored until the lifetime ends or until you delete it:
  up to 30 days without an account, up to 90 with a free profile. A page
  published without a BrewPage account is link-only: it opens for anyone who has
  its link and is not listed. With a connected account you can publish a public
  page, which is listed in the BrewPage gallery and can appear in search engines.
- **The network address** a page was published from is stored with the page.
- **The owner token** is stored only as a one-way hash.
- **Request records** hold the network address, time, request path, result and
  technical headers, without the content, owner token or password. Records of
  changes are kept for up to 30 days and records of reads for up to 10 days.
- **The MCP server's own log** holds the time, tool name, result and duration of a
  call, and a short code that stands for the client and changes every day. It
  holds no content, keys or network addresses.
- **An account connection** is stored with your BrewPage profile so that the
  access token works.
- **Security records**, which can include a network address, can be kept for
  longer to protect the service.

BrewPage does not sell this data. Service providers process data for BrewPage.
One hosts the service. Published content, unlisted pages included, can also be
sent to outside providers that check it automatically. For the current list of
providers, write to the address below.

### Delete your data

- Ask Claude to delete the publication, or open its private management link. A
  deleted publication cannot be restored, and its link stops working.
- Without deletion, the publication is removed after its lifetime ends.
- A routine backup can still hold a deleted publication until a newer backup
  replaces it.
- If you lost the owner token and the management link, write to us.
- Removing the plugin stops new requests. It does not delete what you published.

### Contact

Questions, deletion requests and security reports:
[info@brewpage.app](mailto:info@brewpage.app).
