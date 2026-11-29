# Ravvad — Makkah-based storefront (framework-free)

Ravvad is based in **Makkah, Saudi Arabia**. This build uses pure HTML5, CSS3, and vanilla JavaScript ES modules in the browser, with a dependency-free Node.js HTTP server and SQLite. There is **no React, Tailwind build, frontend compilation, Express, or npm dependency install**.

## Run on Windows

1. Install Node.js 22.5+ (Node 22's `node:sqlite` emits an experimental warning; use a supported recent Node release).
2. Extract the ZIP.
3. Double-click `start.bat` or open a terminal inside the project and run `npm start`.
4. Store: http://localhost:8787/ · Admin: http://localhost:8787/admin/

The database is created automatically at `server/data/ravvad.sqlite` and seeded with 24 catalog products on first launch. Development-only admin credentials are printed in the terminal when no `ADMIN_PASSWORD` was configured. **Set an administrator password before exposing the server.** You can change it from the Admin → Security tab after signing in.

## What works

- Server-backed customer registration/login; salted scrypt passwords; HttpOnly cookie sessions; server CSRF checks; password changes.
- Registered-account order history for **orders placed while signed in**. Guest orders remain available through Track Order with their order number and email (accounts do not automatically inherit unverified guest orders).
- Address book for Saudi delivery addresses; product catalog, browsing, search/category filters, persistent guest cart and admin product editing.
- Local payment simulation for **development only**; official PayPal Sandbox code path when credentials are configured; no real money acceptance.
- Local checkout creates SQLite orders, decrements stock once, and exposes order tracking. Backend validates item sizes/colors and inventory.
- Contact, wholesale, affiliate and newsletter enquiries are saved to SQLite. Admin has Inbox and Returns tabs. Return requests are **manual review** only.
- Admin password change, image validation for uploads, authenticated product editing/order fulfillment, CSRF, request throttling, development payment guards, order privacy, security headers, branded 404/500 pages, and safer HTML escaping.
- Business identity/promo copy revised: **Makkah**, no invented Berlin registration, and **no DEPLOY10 discount**.

## Payment mode

Defaults to local-development payment mode on `NODE_ENV=development`. To test the _official_ PayPal Developer Sandbox (requires **your own sandbox credentials**), set:

```text
PAYPAL_MODE=sandbox
PAYPAL_CLIENT_ID=your-sandbox-client-id
PAYPAL_CLIENT_SECRET=your-sandbox-client-secret
```

In `NODE_ENV=production`, the mock and card-payment simulator cannot be used. This project is **not a live payment system**. PayPal Sandbox creates test-only transactions and requires end-to-end verification with a PayPal developer account. Do **not** enter live PayPal secrets: the app has no production payments integration or webhook-based reconciliation.

## Configuration

Server environment variables are read by the process. This dependency-free server does **not** auto-read `.env` files. On Windows PowerShell use `$env:ADMIN_PASSWORD="..."` before running `npm start`, or set values in your host environment. See `.env.example`.

| Variable                                   | Purpose                                                                                                                                                  |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PORT`                                     | HTTP port, default 8787                                                                                                                                  |
| `NODE_ENV`                                 | `development` or `production`; production disables local payment simulation                                                                              |
| `ADMIN_USER` / `ADMIN_PASSWORD`            | Initial admin username and password; existing passwords can be changed via admin Security                                                                |
| `PAYPAL_MODE`                              | `mock`, `sandbox`, or disabled when production without sandbox                                                                                           |
| `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` | PayPal _sandbox_ credentials; secrets must stay server-side                                                                                              |
| `SITE_URL`                                 | Verified HTTPS production site URL. Without it robots rules block crawling and HTML is noindex. With it the server creates canonical tags and a sitemap. |
| `TRUST_HTTPS=true`                         | Enable HSTS only when HTTPS is fully deployed                                                                                                            |

## Not yet ready for public commerce (owner decisions/external services)

This delivery is a substantially improved **development/sandbox store**, not a legally cleared commercial launch. Before accepting real orders, the owner must provide and verify: an actual domain and support email; Saudi business/legal and privacy information; actual delivery rates, currency and Saudi VAT/tax treatment; payment provider production approval; PayPal webhook verification and refund reconciliation; an email delivery provider for receipt/password resets and notifications; returns/refunds labels and policies; inventory/catalog authenticity, pricing/reviews, and any material/sustainability claims; backups, operational monitoring and security review. Gift cards, live email, carrier shipping quotes, payment refunds, confirmed stockist locations, and password-reset email are **not represented as enabled**.

Browser screenshot regression tests could not be run in the evaluation environment: centrally configured Chromium blocks `localhost` (`ERR_BLOCKED_BY_ADMINISTRATOR`). HTML, CSS, JS, assets, APIs, data, and backend flows were tested separately. Validate UI in your own browser across mobile, tablet, desktop before deployment.

## Project layout

```
public/                 All HTML, CSS, assets and vanilla JS frontend
public/admin/           Protected admin interface (authorization enforced by APIs)
server/server.js        Node.js HTTP APIs, SQLite, sandbox integrations
server/data/            SQLite is generated here at runtime, not shipped
README.md               This document
AUDIT_AND_RELEASE.md    Verification details and remaining launch dependencies
```
