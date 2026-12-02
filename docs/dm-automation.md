# Comment to DM: send your free guide automatically

Someone comments one word under your reel, and a minute later they have your free guide in their DMs. This page explains how that works on Instagram with ManyChat, what it costs, and what Instagram does not allow. The `/dm-autoreplies` skill writes every text and setup step for you from `brand/brand.yaml`.

The path this sets up:

**reel** ("comment TOOLS") → **DM** with the free guide → **a day later**, one friendly follow-up → when you have one, your **paid product**.

## What you need

- An Instagram **Professional** account (Creator or Business). Personal accounts cannot connect to automation tools. You can switch in the Instagram app under account type and tools.
- Access to messages for connected tools turned on in Instagram's message settings. Without it ManyChat shows "connected" but nothing fires.
- A product in `brand/brand.yaml` with a `keyword`:
  ```yaml
  offer:
    products:
      - name: 10 tools you already have in your kitchen
        type: lead_magnet
        keyword: TOOLS
        checkout: { url: https://kilnhour.example/free-guide }
  ```
- A [ManyChat](https://manychat.com) account. ManyChat is an official Meta partner, so it uses Instagram's own messaging API.

## Make it

1. In Claude Code, type `/dm-autoreplies`.
2. Read the three messages it shows you and say OK, or what to change.
3. It writes `MANYCHAT_SETUP.md`, `SAVED_REPLIES.md` and `replies.html` into a `dm/` folder in `reels/content/`. The Kiln Hour example is in [`reels/content/example/dm/`](../reels/content/example/dm/MANYCHAT_SETUP.md).
4. Follow `MANYCHAT_SETUP.md` in ManyChat. Publish each flow, then test from a second account.
5. Keep `replies.html` open on your phone for the replies you send by hand.

## What it costs

Checked on 2026-12-02. Prices change; check the pricing page before you pay.

| Plan | What you get | Source |
|---|---|---|
| Free | Up to **25 active contacts a month** (people who interact with you through ManyChat that month, reset monthly), a few live automations | [Free plan](https://help.manychat.com/hc/en-us/articles/25800197498652-Free-plan), [Active contacts](https://help.manychat.com/hc/en-us/articles/25800323349020-Active-Contacts) |
| Pro | Up to 2,500 active contacts, from about $29 a month billed yearly or $39 monthly | [Pro plan](https://help.manychat.com/hc/en-us/articles/25800228332572-Pro-plan), [pricing](https://manychat.com/pricing) |

ManyChat switched to this model on 2 March 2026. Older guides that say "free up to 1,000 contacts" describe the old plan. 25 people a month is enough to test the setup. A reel that does well can pass that in a day, so plan for Pro once comments pick up.

## What Instagram allows, and what it doesn't

- **The button tap comes first.** Until the person taps or replies, ManyChat sends only the opening DM. Give it a button (*Send it*); when the person taps it, ManyChat may send more, including your link. A button that only opens a website does not count as a tap for this. ([Auto-DM links from comments](https://help.manychat.com/hc/en-us/articles/16654065283100-Quick-Automation-Auto-DM-links-from-comments))
- **24 hours.** You may send automatic messages only within 24 hours of the person's last message or tap. That's why the follow-up waits 23 hours, not three days. A Smart Delay does not reopen the window. ([Messaging windows](https://help.manychat.com/hc/en-us/articles/23358636027932-Understanding-messaging-windows), [Smart Delay](https://help.manychat.com/hc/en-us/articles/14281197046812-Smart-Delay))
- **No reliable "new follower" DM.** Instagram does not let tools message everyone who follows you. ManyChat has a beta called *Follow to DM* that Meta turns on for some accounts only: it fires once per follower, at most one such message per person per week, and users report it stopping without warning. Don't build your funnel on it. Use the welcome flow (someone DMs you first) and a story now and then that says "comment or DM TOOLS". ([Follow to DM, beta](https://help.manychat.com/en/articles/17741911-follow-to-dm-on-instagram-say-hi-to-new-followers-beta))
- **No DM to everyone who comments "nice".** It reads as spam and Instagram can limit your account. Reply to plain comments publicly, or by hand.

## Good habits

- Say in the caption exactly what people get: "Comment TOOLS and I'll DM you the free kitchen tools list."
- Send one follow-up and no second sales push. Someone who isn't ready today can still buy later, as long as you didn't push them away.
- Name ManyChat in your website's privacy policy: it stores the contacts who message you.
- Answer real questions yourself. The automation only covers the routine replies.

## Other tools

ManyChat is the only DM tool this kit documents. CreatorOS is a paid alternative some creators use; the kit has not tested it.

Next: make the free guide itself with the [PDF product builder](product-builder.md), then read [selling.md](selling.md) for the paid step.
