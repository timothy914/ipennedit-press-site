// iPennedIt Publishing: site Worker.
// Serves the static site in ./site and handles the mailing-list form at POST /api/subscribe.
// Each sign-up is emailed to customerservice@spigiproducts.com through the Email Sending
// binding (env.EMAIL), from forms@spigiproducts.com, with Reply-To set to the subscriber.

const TO = 'customerservice@spigiproducts.com';
const FROM = { email: 'forms@spigiproducts.com', name: 'iPennedIt Publishing Website' };
const INTERESTS = { reader: 'Reader', writer: 'Writer', both: 'Reader and writer' };
const MAX = { name: 120, email: 200, page: 300 };
const EMAIL_RE = /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[a-z]{2,}$/i;
const ALLOWED_HOSTS = new Set(['ipenneditpress.com', 'www.ipenneditpress.com', 'localhost', '127.0.0.1']);

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const oneLine = s => (typeof s === 'string' ? s : '').replace(/[\r\n\t]+/g, ' ').trim();
const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const redirect = (url, to) => Response.redirect(new URL(to, url).toString(), 303);

async function readBody(request) {
  const type = request.headers.get('Content-Type') || '';
  if (type.includes('application/json')) return { data: await request.json(), wantsJson: true };
  if (type.includes('application/x-www-form-urlencoded') || type.includes('multipart/form-data')) {
    const fd = await request.formData();
    return { data: Object.fromEntries(fd.entries()), wantsJson: false };
  }
  return { data: null, wantsJson: true };
}

async function subscribe(request, env, url) {
  if (request.method !== 'POST') return json(405, { ok: false, error: 'Method not allowed.' });
  if (Number(request.headers.get('Content-Length') || 0) > 10000) return json(413, { ok: false, error: 'Request too large.' });

  // Only accept submissions from this site.
  const origin = request.headers.get('Origin');
  if (origin) {
    try { if (!ALLOWED_HOSTS.has(new URL(origin).hostname)) return json(403, { ok: false, error: 'Origin not allowed.' }); }
    catch { return json(403, { ok: false, error: 'Origin not allowed.' }); }
  }

  let parsed;
  try { parsed = await readBody(request); } catch { return json(400, { ok: false, error: 'Invalid request.' }); }
  const { data: d, wantsJson } = parsed;
  if (!d || typeof d !== 'object') return json(400, { ok: false, error: 'Invalid request.' });
  const fail = (status, error, fields) => wantsJson ? json(status, { ok: false, error, fields }) : redirect(url, '/subscribed/?error=1');
  const done = () => wantsJson ? json(200, { ok: true }) : redirect(url, '/subscribed/');

  // Spam checks: the hidden "website" field must be empty, and the form must have been open
  // at least 3 seconds. Bots get a quiet success so they don't retry.
  const elapsed = Date.now() - Number(d.t || 0);
  if (oneLine(d.website) || !(elapsed > 3000 && elapsed < 86400000)) return done();

  const f = {
    name: oneLine(d.name),
    email: oneLine(d.email).toLowerCase(),
    interest: INTERESTS[oneLine(d.interest)] || INTERESTS.reader,
    page: oneLine(d.page),
  };
  const errors = {};
  if (!f.email) errors.email = 'Required.';
  else if (!EMAIL_RE.test(f.email) || f.email.length > MAX.email) errors.email = 'Enter a valid email address.';
  if (f.name.length > MAX.name) errors.name = 'Too long.';
  if (Object.keys(errors).length) return fail(422, 'Please check your email address.', errors);

  const when = new Date().toLocaleString('en-US', { timeZone: 'America/Cancun', dateStyle: 'medium', timeStyle: 'short' });
  const rows = [
    ['Name', f.name || '(not given)'],
    ['Email', f.email],
    ['Interested as', f.interest],
    ['Signed up', when],
    ['Page', f.page.slice(0, MAX.page) || url.origin],
  ];
  const subject = `[iPennedIt] New sign-up (${f.interest}): ${f.name || f.email}`.slice(0, 200);
  const text = rows.map(([k, v]) => `${k}: ${v}`).join('\n') +
    '\n\nThis person joined the iPennedIt mailing list at ipenneditpress.com. Reply to this email to reach them directly.';
  const html = `<div style="font-family:Georgia,serif;color:#0F1E2D;max-width:600px">
<p style="font:600 11px/1.4 Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#7A6530;margin:0 0 12px">iPennedIt Publishing · New mailing-list sign-up</p>
<table cellpadding="8" style="border-collapse:collapse;width:100%">${rows.map(([k, v]) =>
  `<tr><td style="vertical-align:top;font:600 12px Arial,sans-serif;color:#5A6573;width:120px;border-bottom:1px solid #D8CFB8">${esc(k)}</td><td style="font-size:16px;line-height:1.5;border-bottom:1px solid #D8CFB8">${esc(v)}</td></tr>`).join('')}</table>
<p style="font:12px Arial,sans-serif;color:#5A6573">Reply to this email to reach the subscriber directly.</p></div>`;

  try {
    await env.EMAIL.send({ to: TO, from: FROM, replyTo: f.name ? { email: f.email, name: f.name } : f.email, subject, text, html });
  } catch (e) {
    console.log('send failed', e && e.code, e && e.message);
    return fail(502, 'We could not add you just now. Please try again in a moment.');
  }
  return done();
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/subscribe') return subscribe(request, env, url);
    if (url.pathname.startsWith('/api/')) return json(404, { ok: false, error: 'Not found.' });
    return env.ASSETS.fetch(request);
  },
};
