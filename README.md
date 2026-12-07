# iPennedIt Publishing website (ipenneditpress.com)

Static site (plain HTML/CSS/JS, no framework), hosted on Cloudflare Workers (static assets).

| Folder | What it is |
|---|---|
| `site/` | **The live website.** The Worker serves this folder as-is. |
| `src/build.py` | Generates every page in `site/` from the shared header, nav and footer. |
| `worker/index.js` | The site Worker: serves `site/` and handles the mailing-list form at `POST /api/subscribe`. |

## Making changes
1. Edit `src/build.py` (copy, pages, nav) or files in `site/css`, `site/js`, `site/img`.
2. Run `python3 src/build.py` to regenerate the pages.
3. Commit and push. Cloudflare redeploys automatically.

## Hosting (Cloudflare Workers, static assets)
- Worker: **ipennedit-press-site**, Git-connected to this repo, branch `main`.
- `wrangler.jsonc` points the Worker at `worker/index.js`, serves the `site/` folder as static assets, and binds Email Sending. Deploy command: `npx wrangler deploy` (Cloudflare's default).
- Custom domains: ipenneditpress.com and www.ipenneditpress.com.

## Roadmap
- Issue preview pages for The Frequency (public)
- The Reading Room: members-only interactive issues, checked on the server before they load
- Membership sign-up and payments

Fonts: EB Garamond and Montserrat, both under the SIL Open Font License (see `site/fonts`).

## Mailing list
- The sign-up form (home page, The Frequency page) posts to `/api/subscribe`.
- Each sign-up is emailed to **customerservice@spigiproducts.com** from forms@spigiproducts.com (Reply-To = the subscriber),
  with their name, email and interest (Reader, Writer or both).
- Spam protection: a hidden honeypot field and a minimum time on page; other sites cannot post to the form.
- Local test: `npx wrangler dev`, then submit the form. Emails are written to `.wrangler/tmp/email/` instead of being sent.
