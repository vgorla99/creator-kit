# Selling: pick a checkout and set your prices

You have reels that bring people in, a [comment-to-DM](dm-automation.md) setup and a [free guide](product-builder.md). This page covers the step after that: where people pay, what each checkout costs you, and how to set a fair price in each country. At the end you write it all into `brand/brand.yaml`.

## Free first, paid second

1. **Free guide (lead magnet).** Someone comments your keyword and gets the guide. You get a new follower, and often an email address.
2. **One check-in.** The day after, you ask how it went. Questions come back, and you learn what people get stuck on.
3. **Paid product.** It solves the next problem after the free guide. Kiln Hour's free guide covers tools; a paid one could be six guided clay nights. Mention it once, in the check-in or a later reel, with the price written out.

Build the free part first and run it for a few weeks. The questions people send you are the outline of the paid product.

## Compare the checkouts

All numbers checked on 2026-12-02 on each vendor's own pricing page. Fees change: open the source link before you decide.

| | systeme.io | Gumroad | Hotmart | Stripe Payment Links |
|---|---|---|---|---|
| Monthly cost | Free plan; paid from $17/month | none | none | none |
| Fee per sale | 0% from systeme.io; your payment provider (Stripe or PayPal) charges its usual fee | 10% + $0.50 on sales from your own link; 30% on sales through Gumroad's Discover marketplace | 9.9% + a small fixed fee per sale up to €10K revenue a year, lower above that | EEA cards 1.5% + €0.25; cards from outside the EEA 3.15% + €0.25, plus 2% if the currency is converted |
| EU VAT and sales tax | Not handled for you (the pricing page doesn't say it acts as merchant of record) | Handled: Gumroad is the merchant of record and collects and pays sales tax worldwide | Not stated on the pricing page; ask before you rely on it | Your job. Stripe Tax can calculate it for 0.5% per sale; Stripe Managed Payments (merchant of record) adds 3.5% |
| Affiliates | Yes, on every plan | Not on the pricing page | Yes, a core feature | No |
| Brazil | Mercado Pago integration; Pix not confirmed | Pix and instalments not confirmed | Instalments up to 12x; Pix not confirmed on the pricing page | Pix not confirmed |
| Also gives you | Email list, sales pages, free-guide funnels, courses | Simple product page, PDF delivery | Course area, big affiliate marketplace | Just the payment link |
| Free plan limits | 2,000 contacts, 3 funnels, 1 course, 1 blog, 1 custom domain | none | none | none |
| Source | [systeme.io/pricing](https://systeme.io/pricing) | [gumroad.com/pricing](https://gumroad.com/pricing) | [hotmart.com/es/precios](https://hotmart.com/es/precios) | [stripe.com/ie/pricing](https://stripe.com/ie/pricing) (Ireland, EUR) |

"Merchant of record" means the platform is the seller in the eyes of the tax office. It charges the right VAT in each country and pays it for you. Without that, selling a PDF to someone in another EU country means you charge their country's VAT and declare it (through the EU's OSS scheme), unless a tool does it for you. If that sentence worries you, pick Gumroad.

### Which one

- **Free guide, email list, everything in one place:** systeme.io on the free plan. Kiln Hour's example uses it (`provider: systeme`).
- **First paid product, no tax paperwork:** Gumroad. You pay more per sale, and in return it handles VAT.
- **Audience in Brazil or Latin America, or you want affiliates to sell for you:** Hotmart. Check Pix and the fixed fee on the live page first.
- **Lowest fees and you already handle VAT:** Stripe Payment Links.

You can mix them: the free guide on systeme.io, the paid product on Gumroad.

## Set a price per region

A price that feels fair in Germany is a lot of money in Brazil. Purchasing power parity (PPP) measures how far money goes in each country. The **price level** below says what a basket that costs $1.00 in the US costs in that country, in dollars.

World Bank data for 2025, checked on 2026-12-02: PPP conversion factor ([PA.NUS.PPP](https://data.worldbank.org/indicator/PA.NUS.PPP)) divided by the official exchange rate ([PA.NUS.FCRF](https://data.worldbank.org/indicator/PA.NUS.FCRF)).

| Region | Price level | 49 USD becomes | Round it to |
|---|---|---|---|
| US | 1.00 | 49 USD | 49 USD |
| UK | 0.89 | 33 GBP | 35 GBP |
| EU (Germany) | 0.80 | 35 EUR | 35 EUR |
| EU (Portugal) | 0.60 | 26 EUR | (one EU price: 35 EUR) |
| Poland | 0.52 | 97 PLN | 99 PLN |
| Mexico | 0.54 | 506 MXN | 499 MXN |
| Brazil | 0.46 | 125 BRL | 127 BRL |
| India | 0.23 | 983 INR | 999 INR, or 1,699 INR with a 40% floor (step 5) |

How to do it for your product:

1. Pick your US price. Use the price of something similar your audience already buys.
2. Multiply by the price level, then by the exchange rate to get the local currency. Or skip the maths and ask Claude: "price 49 USD for EU, UK, BR with the World Bank price levels".
3. Round to a number that looks normal locally: 35, 99, 127, 499. Pick prices that end the way local shops end theirs.
4. Keep one price for the whole euro area. Most checkouts can't charge Portugal less than Germany, and people share links.
5. Very low price levels can push a price below your fees. With Gumroad, 10% + $0.50 on a $10 sale is 15%, so set a floor: many creators don't go below 40% of the US price.

## Write it into brand.yaml

```yaml
offer:
  summary: small online hand-building workshops, 6 people per group
  products:
    - name: 10 tools you already have in your kitchen
      slug: kitchen-tools
      type: lead_magnet
      keyword: TOOLS
      checkout: { provider: systeme, url: https://kilnhour.example/free-guide }
    - name: Six clay nights
      type: paid
      keyword: CLAY
      checkout: { provider: gumroad, url: https://kilnhour.example/clay-nights }
      prices: { US: "49 USD", EU: "35 EUR", UK: "35 GBP", BR: "127 BRL" }
```

Then run `npm run brand:check`. A paid product without `checkout` or `prices` fails with a message that says what to add. The second product is an example; Kiln Hour's real file only has the free guide.

Each region code is up to you (US, EU, UK, BR, LATAM). Use the same codes in your checkout's regional prices, so the DM replies quote the right one.

## Before the first sale

- [ ] Buy your own product once with a real card, then refund it. Check the email, the download and the receipt.
- [ ] Your website's privacy policy names the checkout and the DM tool.
- [ ] The price in brand.yaml matches the price on the checkout page.
- [ ] The DM check-in mentions the paid product once, with the price written out.
