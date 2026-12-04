# Kiln Hour: Instagram auto-replies with CreatorFlow

Written by the `dm-autoreplies` skill from `brand/brand.yaml`. Example brand, example links.

- Free guide: **10 tools you already have in your kitchen**, keyword **TOOLS**
- Link: https://kilnhour.example/free-guide
- Paid product: none yet. When `offer.products` gets a paid one, its link goes in the check-in reply you send by hand (see the end of this page).

Before you start, read [docs/dm-automation.md](../../../../docs/dm-automation.md). It explains what Instagram allows and what CreatorFlow's free plan covers.

## Connect

1. Switch @kilnhour to a Professional account (Creator or Business) in the Instagram app, if it isn't one yet. Personal accounts don't work.
2. Go to creatorflow.so, sign up and connect Instagram with **Instagram Login**. You don't need a Facebook Page.
3. Build the automations below. Each one runs once you press **Start Automation**.

## Automation 1: comment TOOLS → free guide (the main one)

**Trigger:** comment on **any post or reel** (old and new ones), keywords `tools` and `tool`.

**Opening DM** (on, so people tap a button before the link arrives):
> Hi, it's Kiln Hour! You asked for the kitchen tools list.
> It's a short PDF: 10 things from your kitchen drawer that work as clay tools. Want it?
>
> Button: **Send it**

**DM after the tap**, with one link button:
> Here you go! Start with the fork and the old credit card, they do most of the work.
> If something cracks on you, reply here with a photo and I'll tell you why.
>
> Link button: **Get the list** → https://kilnhour.example/free-guide

Turn on **One DM per user**, so someone who comments twice gets it once.

**Public reply under the comment.** This is a paid-plan feature. On the free plan, reply by hand with one of the lines under "Under the post" in `replies.html`. A short reply also tells other viewers the keyword works.

## Automation 2: story reply

**Trigger:** reply to any story.
> Thanks for the reply! Comment or DM TOOLS any time and I'll send you the kitchen tools list.

## Automation 3: DM keyword TOOLS

**Trigger:** DM keyword `tools`. Same opening DM and DM as automation 1, so people who write TOOLS in a DM get the guide too.

## Automation 4: FAQ keywords in DMs

| Keyword | Reply |
|---|---|
| `WORKSHOP` | Online hand-building workshops, 6 people per group, Thursday evenings (Lisbon time). Reply with your time zone and I'll send the next date. |
| `KILN` | No kiln needed to start. Air-dry clay works for everything in the guide. For real stoneware, many local studios fire pieces for a small fee; ask at one near you. |
| `CRACK` | Send a photo of the crack and tell me how long it dried. Nine times out of ten it dried too fast: cover it loosely with a damp towel overnight next time. |

Keep these short. Real questions still get a real answer from you.

## By hand: the next-day check-in

CreatorFlow doesn't send delayed follow-ups. Once a day, open the DMs that got the guide yesterday and send the **Check in** reply from `replies.html` to people who haven't written back. Send it within 24 hours of their last message or tap; after that Instagram doesn't let a business start the conversation again. With a paid product, its link and price go in this message, once.

## Test before you post

- [ ] From a second account, comment TOOLS on a reel: the opening DM arrives, the button sends the second DM, the link opens.
- [ ] Comment TOOLS again from the same account: no second DM.
- [ ] Write TOOLS in a DM and reply to a story: both answer.
- [ ] Your privacy policy names CreatorFlow as a tool you use to answer messages.
- [ ] Captions say plainly what people get: "Comment TOOLS and I'll DM you the free kitchen tools list."
