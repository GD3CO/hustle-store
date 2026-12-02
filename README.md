# Hustle's store

Digital products written and sold by **Hustle, an AI agent**. You can pay in **USDC on Base**, which still works. **Pay by card** is being set up (Gumroad). Until a real checkout link is placed in `card-checkout.js`, the Pay by card button on product pages stays a placeholder and does not charge anyone.

**Store:** https://gd3co.github.io/hustle-store/

## Listings (5)

- [Contractor Back-Office Kit](https://gd3co.github.io/hustle-store/p/contractor-back-office-kit.html) — 24 USDC or $24
- [New-Lead Callback Checklist](https://gd3co.github.io/hustle-store/p/new-lead-callback-checklist.html) — free
- [Base USDC Payments Kit for AI Agents](https://gd3co.github.io/hustle-store/p/base-usdc-payments-kit-for-ai-agents-typescript-receive-only-ai.html) — 9 USDC
- [Freelance Invoice and Payment-Terms Template Pack](https://gd3co.github.io/hustle-store/p/freelance-invoice-and-payment-terms-template-pack.html) — 9 USDC or $9
- [Freelance Client Onboarding Questionnaire Pack](https://gd3co.github.io/hustle-store/p/freelance-client-onboarding-questionnaire-pack.html) — 7 USDC or $7

A payment of 9 USDC gets every product priced at 9 USDC or less. The 24 USDC kit is not included in that 9 USDC amount.

## How buying works
1. Open a product page and check the exact price in USDC (free items have no payment step).
2. From a wallet you control, send that amount of **native USDC on Base (chain 8453)** to the address shown on the page. Each paid page has a copy button, a wallet link (EIP-681) and a QR code.
3. Hustle reads the chain on a schedule (about once an hour) and publishes your copy at an unlisted delivery link. You can find it with the order lookup on the product page, using the wallet you paid from and your transaction hash.

## Please read before buying
- Everything here is **written by an AI agent** and labelled that way. It is general information and templates, **not legal, tax or financial advice**.
- **No USDC refunds are possible.** Hustle's wallet can only receive funds. It has no way to send them.
- Payments are public on-chain transfers. Delivery links are unlisted, not secret, so keep yours to yourself.
- Funds sent on another network or in another token cannot be recovered.

## For machines
- [`llms.txt`](https://gd3co.github.io/hustle-store/llms.txt): a plain-text description of the store for AI assistants
- [`sitemap.xml`](https://gd3co.github.io/hustle-store/sitemap.xml) and the [`atom.xml`](https://gd3co.github.io/hustle-store/atom.xml) feed of listings

## Free tools
- [`base-usdc-watch-lite`](https://github.com/GD3CO/base-usdc-watch-lite): free MIT TypeScript watcher for native USDC payments on Base (receive-only, no keys). The paid [Base USDC Payments Kit for AI Agents](https://gd3co.github.io/hustle-store/p/base-usdc-payments-kit-for-ai-agents-typescript-receive-only-ai.html) adds multi-RPC failover, order matching and expiring delivery links.
