# Comment to DM: send your free guide automatically

Someone comments one word under your reel, and a minute later they have your free guide in their DMs. This page explains how that works on Instagram with CreatorFlow, what it costs, and what Instagram does not allow. The `/dm-autoreplies` skill writes every text and setup step for you from `brand/brand.yaml`.

The path this sets up:

**reel** ("comment TOOLS") → **DM** with the free guide → **next day**, one friendly check-in → when you have one, your **paid product**.

## What you need

- An Instagram **Professional** account (Creator or Business). Personal accounts can't connect to automation tools. You can switch in the Instagram app's settings.
- A product in `brand/brand.yaml` with a `keyword`:
  ```yaml
  offer:
    products:
      - name: 10 tools you already have in your kitchen
        type: lead_magnet
        keyword: TOOLS
        checkout: { url: https://kilnhour.example/free-guide }
  ```
- A [CreatorFlow](https://creatorflow.so) account. It connects with Instagram Login through Meta's official API, so you don't need a Facebook Page. ([Connect Instagram](https://creatorflow.so/help/getting-started/connect-instagram))

## Make it

1. In Claude Code, type `/dm-autoreplies`.
2. Read the messages it shows you and say OK, or tell it what to change.
3. It writes `DM_SETUP.md`, `SAVED_REPLIES.md` and `replies.html` into a `dm/` folder in `reels/content/`. The Kiln Hour example is in [`reels/content/example/dm/`](../reels/content/example/dm/DM_SETUP.md).
4. Follow `DM_SETUP.md` in CreatorFlow, then test from a second account.
5. Keep `replies.html` open on your phone for the replies you send by hand.

## What it costs

Checked on 2026-12-02 on [creatorflow.so/pricing](https://creatorflow.so/pricing). Prices change, so check that page before you pay.

| Plan | Price | What you get |
|---|---|---|
| Free | $0 | 1 Instagram account, **500 DMs a month**, comment-to-DM, story replies, DM keywords, an opening DM with a button, unlimited automations |
| Pro | $15 a month, or $12 a month billed yearly | 2 accounts, 5,000 DMs a month each, plus public comment replies, a follow gate, an email gate and link tracking |
| Growth | $30 a month, or $24 a month billed yearly | 5 accounts, 10,000 DMs a month each |

The free plan covers a creator who is starting out. 500 DMs is 500 people getting the guide each month. If a reel takes off and you run out, Pro also sells extra DMs that never expire.

## What it does and doesn't do

Checked on 2026-12-02 in CreatorFlow's help pages ([first automation](https://creatorflow.so/help/getting-started/create-first-automation), [automation types](https://creatorflow.so/help/getting-started/automation-types)).

- **Any post, old or new.** One automation can watch every post and reel, including the ones you post later.
- **The opening DM.** A short first message with a button. The link arrives after the tap. People see the guide is coming, and you avoid a cold message with a link in it. It's on every plan.
- **No public reply on the free plan.** Reply under the comment yourself with a short line from `replies.html`. That also shows other viewers the keyword works.
- **No delayed follow-ups.** The next-day check-in is a saved reply you send by hand. Instagram lets a business send messages only within 24 hours of the person's last message or tap, so send it the next day, not three days later ([Meta's 24-hour window, explained by ManyChat](https://help.manychat.com/hc/en-us/articles/23358636027932-Understanding-messaging-windows)).
- **No "new follower" DMs.** CreatorFlow doesn't message people when they follow you, and Instagram doesn't let tools reach everyone who follows. Post a story now and then that says "comment or DM TOOLS" instead.
- **Don't DM everyone who comments "nice".** It reads as spam, and Instagram can limit your account.

## Good habits

- Say in the caption exactly what people get: "Comment TOOLS and I'll DM you the free kitchen tools list."
- Send one check-in and no second sales push. Someone who isn't ready today can still buy later, as long as you didn't push them away.
- Name CreatorFlow in your website's privacy policy: it handles the messages people send you.
- Answer real questions yourself. The automation only covers the routine replies.

## Other tools

ManyChat does the same and also sends delayed follow-ups. Its free plan is smaller, though: since 2 March 2026 it covers 25 active contacts a month ([ManyChat free plan](https://help.manychat.com/hc/en-us/articles/25800197498652-Free-plan), checked on 2026-12-02). The texts the skill writes work in either tool.

Next: make the free guide itself with the [PDF product builder](product-builder.md), then read [selling.md](selling.md) for the paid step.
