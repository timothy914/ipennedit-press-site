# iPennedIt Publishing website (ipenneditpress.com)

Static site (plain HTML/CSS/JS, no framework), hosted on Cloudflare Workers (static assets).

| Folder | What it is |
|---|---|
| `site/` | **The live website.** The Worker serves this folder as-is. |
| `src/build.py` | Generates every page in `site/` from the shared header, nav and footer. |

## Making changes
1. Edit `src/build.py` (copy, pages, nav) or files in `site/css`, `site/js`, `site/img`.
2. Run `python3 src/build.py` to regenerate the pages.
3. Commit and push. Cloudflare redeploys automatically.

## Hosting (Cloudflare Workers, static assets)
- Worker: **ipennedit-press-site**, Git-connected to this repo, branch `main`.
- `wrangler.jsonc` tells the Worker to serve the `site/` folder. Deploy command: `npx wrangler deploy` (Cloudflare's default).
- Custom domains: ipenneditpress.com and www.ipenneditpress.com.

## Roadmap
- Issue preview pages for The Frequency (public)
- The Reading Room: members-only interactive issues, checked on the server before they load
- Membership sign-up and payments

Fonts: EB Garamond and Montserrat, both under the SIL Open Font License (see `site/fonts`).
