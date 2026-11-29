# Ravvad implementation & release status

## Implemented in this pass

- Makkah, Saudi Arabia replaces fictional Berlin/GmbH headquarters claims across storefront materials.
- `DEPLOY10` removed from all storefront source material. No fake coupon claims.
- Corrected malformed `about.html`; fixed skip-to-main anchors and many missing label associations.
- Removed misleading `example.com` metadata. All pages are noindex until a verified `SITE_URL` is configured; the server then generates canonical metadata and sitemap.
- Replaced inaccurate shipping, returns, terms, cookie/privacy, sustainability, press, store, career, affiliate and wholesale statements with truthful current-state information.
- Removed 7 dummy `href="#"` download links and retired unsupported gift-card purchase links.
- Customer password hashes in SQLite, server sessions, auth CSRF, account orders matched by authenticated customer ID, saved addresses, password changes; old browser-local auth state is cleared.
- Contact, newsletter, affiliate, wholesale enquiries saved to server; admin inbox and manual return requests implemented.
- Local card simulation blocked outside development; local PayPal flow disabled in production; unprotected order-by-number GET removed.
- Checkout variant validation and Saudi delivery restriction; mock tax collection disabled until actual tax calculation is approved. Current price/shipping amounts remain USD test data.
- Admin login throttling, order lookup throttling, CSP/conditional HSTS, admin password changing, image signature checking, safe cancellation refusal without real refund workflow, safer rendering and branded 500.
- Cart restore from server when browser cart empty, correct category search, homepage wishlist interaction, account #orders navigation, preserve cart on Buy Now.
- Repaired incorrect review UI label (featured reviews), self-related product record, and improved cart-stock clamping.

## Still requires real owner/provider configuration

- No live PayPal or card payments; sandbox credentials not provided, so official PayPal end-to-end buyer authorization is **not validated** here.
- No SMTP/transactional email provider. Messages and subscriber emails are **stored** but no mail is sent; password reset email, shipping emails, order receipts, return labels and campaigns are disabled.
- No automated refund, shipping label, VAT rate engine or carrier API. Paid orders cannot be cancelled using an unsafe status-only change.
- Not a legal opinion: Saudi commercial registration, privacy policy, tax obligations and consumer terms require owner/legal review. Makkah is the location supplied by the owner; no street address invented.
- Unverified claims, product figures, gallery and review figures must be checked by business owner. Promotional sale flags in seeded catalog are catalog-level test data.
- Admin and customer data are in SQLite; configure appropriate data backups, migrations, audit logs, monitoring and server hardening before traffic.
- Chromium in this environment returned `ERR_BLOCKED_BY_ADMINISTRATOR` for localhost, so independent visual testing on devices is still essential.

## Repeatable verification performed

All 61 public HTML files served, all 24 product IDs resolved, dynamic SQLite seed worked, all JS files syntax-checked, clean customer registration/login/session/logout tested, saved address CRUD tested, invalid variant and non-Saudi checkout rejected, valid mock capture set Paid and decremented stock once, wrong order lookup email rejected, customer order history returned only signed-in orders, return request saved, admin API role checks and admin inbox/return review passed. A fresh database is _not_ included in the ZIP (test orders/accounts excluded).
