---
name: dm-autoreplies
description: Write the creator's Instagram comment-to-DM setup for CreatorFlow (four automations), saved replies per language and a tap-to-copy replies.html page, all from brand.yaml (offer, voice, contact). Use when someone types /dm-autoreplies, asks for "comment X to get the guide", auto-DMs, CreatorFlow, ManyChat, keyword replies, saved replies, or wants people who comment to get the free guide or the buy link.
---

# DM auto-replies

You help a non-developer turn comments into DMs that deliver their free guide, and later their paid product. They will click the automations together in CreatorFlow themselves; you write every text and every step. Be brief and plain. Run commands from the Creator Kit folder.

## Read first

- `brand/brand.yaml`: `brand.name`, `brand.handle`, `brand.language`, `voice` (tone, do, dont, sample_caption), `offer.summary`, `offer.products` (each product's `name`, `type`, `pitch`, `keyword`, `checkout.url`, `prices`), `contact.hours`.
- `docs/dm-automation.md`: the Instagram rules and the CreatorFlow plan facts (free plan: 500 DMs a month, opening DM with a button, no public replies, no delayed follow-ups). Say them to the creator in your own words; don't promise anything it says is not possible.

If `offer.products` has no product with a `keyword`, stop and ask for one thing to give away and one word people would comment for it (example: *10 tools you already have in your kitchen*, keyword *TOOLS*). Offer to save it with `/brand-intake`; don't edit brand.yaml yourself.

## Where the files go

`reels/content/<folder>/dm/`, next to the month plans. The example brand uses `reels/content/example/dm/`; a real creator uses `reels/content/dm/` unless they name a folder.

1. `DM_SETUP.md`: connect steps and four automations (below), the by-hand check-in, then a test checklist.
2. `SAVED_REPLIES.md` in `brand.language`, plus `SAVED_REPLIES.<lang>.md` for each extra language the creator asks for. Format, so the page builder can read it:
   ```
   ## Label  [/shortcut]
   When: one line on when to send it

   The text, as it will be pasted.
   ```
   The last section is `## Under the post` with one `- ` bullet per public comment reply.
3. `replies.html`: run `node .claude/skills/dm-autoreplies/replies-page.mjs reels/content/<folder>/dm`. It reads the saved replies and the brand colours and writes a page with a Copy button per reply. Never write the HTML by hand.

## The four automations

1. **Comment keyword → DM.** Trigger: comments on any post or reel (old and new), with the product's keyword plus its singular or plural. An opening DM with one button (*Send it*), then a DM with the guide's link as a link button. One DM per user on. Public comment replies are a paid feature: write three short ones for `## Under the post` so the creator can paste them by hand.
2. **Story reply.** One line of thanks that names the keyword.
3. **DM keyword.** The same keyword in a DM gets the same opening DM and guide.
4. **FAQ keywords in DMs.** Two to four keywords for questions the creator gets often (ask them which). Short answers; real questions still get a personal reply.

CreatorFlow has no delayed follow-ups and no new-follower DMs. Write a `Check in` saved reply the creator sends by hand the next day, inside Instagram's 24-hour window. When a paid product exists, its link and its price go in that check-in, once.

## Texts

- Write in the brand's voice: follow `voice.do` and `voice.dont`, match the length and feel of `voice.sample_caption`.
- Each message says who is writing (the brand name), what they get, and one next step. One emoji at most.
- Links only from `offer.products[].checkout.url`. Prices only from `offer.products[].prices`, written out with the currency. Never make up a link, price, date or discount.
- No pressure lines ("only 3 left", "last chance") unless they are true and the creator asks for them.
- Run every text through the `humanizer` skill if it is installed. Read it back once yourself: would the creator say this out loud?

## Stop and show

Before writing files, show the creator the opening DM, the message after the tap and the check-in, and ask: "Does this sound like you?" Write the files after their OK. Then tell them:

1. Open `replies.html` in a browser on their phone or computer.
2. Follow `DM_SETUP.md` from the top. Each automation runs once they press Start Automation.
3. Test from a second account before posting the reel that asks for the comment.

If the creator already uses ManyChat, the same texts work there; build the four automations as flows and use a 23-hour Smart Delay for the check-in.

Never connect an account, log in or publish anything for them.
