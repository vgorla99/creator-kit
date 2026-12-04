# Get found: Google, Bing, maps and AI search

Your site is live. This page is about the people who search for what you do and haven't seen your reels yet. The site template already does the technical part: a sitemap, `llms.txt`, and structured data built from `brand/brand.yaml`. What's left is a handful of free listings, each filled in with exactly the same details.

Print your own checklist, filled in from your brand file:

```
npm run get-found
```

`/site-builder` prints it for you at launch.

## 1. One name, one set of details

Search engines and AI assistants match your listings by comparing them. "Kiln Hour", "KilnHour Studio" and "kiln hour pottery" look like three businesses. Pick one spelling and use it on the site, every profile and every listing.

The details live in the `contact` block of `brand/brand.yaml`:

```yaml
contact:
  name: Kiln Hour
  email: hello@kilnhour.example
  address:
    city: Lisbon
    country: PT
  service_area: Lisbon and online
  hours:
    - "Th 18:00-21:00"
```

Everything is optional. Leave out what you don't want public, and never put your home street address there.

The site turns this block into structured data (JSON-LD) on the home and contact pages:
- with an `address` or a `service_area` it describes a **LocalBusiness**, with your hours;
- with only a name, email or phone it describes a **Person**;
- with no `contact` block it adds nothing.

Check it with Google's [Rich Results Test](https://search.google.com/test/rich-results): paste your home page address, and the local business item should show no errors. Local business is one of the types Google supports ([search gallery](https://developers.google.com/search/docs/guides/search-gallery), checked on 2026-12-02).

## 2. Google Search Console and Bing

1. **Google Search Console:** add your site and submit the sitemap. Steps in [search-console.md](search-console.md).
2. **Bing Webmaster Tools:** sign in at [bing.com/webmasters](https://www.bing.com/webmasters), open My Sites and click **Import**. Let it read your Search Console account and pick your site. It's verified straight away, with no code to paste ([Bing's guide](https://blogs.bing.com/webmaster/2019/9/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools/), checked on 2026-12-02). Then open Sitemaps and check yours is listed; if it isn't, add `https://yourdomain/sitemap.xml` there.

## 3. Maps: only if people meet you somewhere

**Google Business Profile** is for businesses that meet customers in person, at your place or theirs. Google's rules say a business "must make in-person contact with customers during its stated hours", and online-only businesses aren't eligible ([eligibility](https://support.google.com/business/answer/13763036), [guidelines](https://support.google.com/business/answer/3038177), checked on 2026-12-02).

- You have a studio people visit: list it with the address.
- You go to people (workshops at their place, private lessons): list it as a service-area business and hide the address.
- You only sell online: skip it. A profile that breaks the rules can be suspended, and that hurts more than having none.

Kiln Hour's example runs in-person clay nights in Lisbon as well as online ones, so it qualifies as a service-area business. A purely online brand would leave `address` and `service_area` out.

**Apple Business Connect** ([businessconnect.apple.com](https://businessconnect.apple.com)) does the same for Apple Maps. It's free: you sign in with an Apple Account, Apple verifies the business, and you claim and edit your place card ([Apple's announcement](https://www.apple.com/newsroom/2023/01/introducing-apple-business-connect/), checked on 2026-12-02). Use the same details as on Google.

**Reviews:** after a workshop or a sale, ask people to leave a Google review in their own words. Never offer anything in return; Google's rules forbid paid reviews.

## 4. AI search (ChatGPT, Gemini, Perplexity, Copilot)

AI assistants answer from pages they can read and trust. Three things help, and the kit already does the first:

- **`llms.txt`:** a plain map of your site for AI tools ([llmstxt.org](https://llmstxt.org/)). The site template writes it from your pages and your `offer`.
- **Answer long questions.** People ask assistants whole questions: "why does my air-dry clay crack overnight?". Write one article per question and answer it in the first paragraph, then explain. `/niche-research` finds the questions, and the template's article page has an FAQ block for them.
- **Be the same everywhere.** Same name, same short description, profiles that link to your site and a site that links back. That's how an assistant decides your reels, your site and your map listing are one business.

## Checklist

`npm run get-found` prints this with your details filled in:

1. Same name and details everywhere
2. Google Search Console: site added, sitemap submitted
3. Bing Webmaster Tools: imported from Search Console, sitemap listed
4. Rich Results Test: no errors on the home and contact pages
5. Google Business Profile and Apple Business Connect, only if people meet you in person
6. Every social profile links to the site with the same name
7. `llms.txt` is live, and you have one article per long question
8. A review request after each workshop or sale
