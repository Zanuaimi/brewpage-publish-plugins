# Privacy policy of the BrewPage plugin for Claude

Last updated: 2026-12-12.

This policy covers the `brewpage` plugin in this folder: its skill and the one
server it declares, the BrewPage MCP server. BrewPage is run by the plugin's
author. The privacy policy on the BrewPage website covers the hosting service
itself; the description page in this folder links to it.

The plugin is text and configuration. It contains no program, so it collects and
stores nothing by itself. The only server it connects Claude to is BrewPage.

## What is sent to BrewPage, and when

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

## What comes back

- The link of the publication, its access, its expiry and notices.
- After a publish without an account: an **owner token** and a **private
  management link**. Anyone who has either one can change or delete the
  publication. They appear in your conversation, so keep that conversation
  private and save them in a safe place.
- When you ask for it: the content you read, your list of publications, their
  settings and statistics, and other data of your BrewPage account.

Your conversation, including these results, is handled by Anthropic under its
own privacy policy.

## What BrewPage does with it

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
providers, write to the support address.

## Delete your data

- Ask Claude to delete the publication, or open its private management link. A
  deleted publication cannot be restored, and its link stops working.
- Without deletion, the publication is removed after its lifetime ends.
- A routine backup can still hold a deleted publication until a newer backup
  replaces it.
- If you lost the owner token and the management link, write to us.
- Removing the plugin stops new requests. It does not delete what you published.

## Contact

For questions, deletion requests and security reports, write to the support
address on the description page in this folder.
