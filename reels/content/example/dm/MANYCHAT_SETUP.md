# Kiln Hour: Instagram auto-replies with ManyChat

Written by the `dm-autoreplies` skill from `brand/brand.yaml`. Example brand, example links.

- Free guide: **10 tools you already have in your kitchen**, keyword **TOOLS**
- Link: https://kilnhour.example/free-guide
- Paid product: none yet. When `offer.products` gets a paid one, flow 1 adds its link the next day.

Before you start, read [docs/dm-automation.md](../../../../docs/dm-automation.md): it explains the rules Instagram sets and what the free plan covers.

## Connect

1. Switch @kilnhour to a Professional account (Creator or Business) in the Instagram app, if it isn't one yet.
2. In Instagram, turn on access to messages for connected tools (Settings → Messages and story replies → Message controls → Connected tools → Allow access to messages).
3. Go to manychat.com, sign up with Instagram and pick @kilnhour.
4. Build the four flows below. A flow only runs once you press **Publish**.

## Flow 1: comment TOOLS → free guide (the main one)

**Trigger:** Instagram → Post or Reel comments → *any post or reel* (including future ones) → comment contains `tools` (add `tool` too).

**Public reply under the comment.** Turn on several so they rotate:
1. Sent you a DM 🧑‍🍳
2. Check your DMs, the list is there.
3. Done. Look in your message Requests if you don't see it.

**Opening DM** (with a button, so they tap first):
> Hi, it's Kiln Hour! You asked for the kitchen tools list.
> It's a short PDF: 10 things from your kitchen drawer that work as clay tools. Want it?
>
> Button: **Send it**

**After the tap:**
> Here you go: https://kilnhour.example/free-guide
> Start with the fork and the old credit card, they do most of the work.
> If something cracks on you, reply here with a photo and I'll tell you why.

**Next day (optional).** Add a Smart Delay of 23 hours, with the condition *did not reply*:
> Did you try any of the tools? Which one felt odd in your hand?

Keep this one a question with no sales pitch. With a paid product, this is where its link goes, once, with the price written out.

## Flow 2: story reply

**Trigger:** Instagram → Story reply → any story.
> Thanks for the reply! Comment or DM TOOLS any time and I'll send you the kitchen tools list.

## Flow 3: welcome on the first DM

**Trigger:** Default reply, set to run **once per contact**, not on every message.
> Hi, thanks for writing! It's Kiln Hour. I read every message and will answer soon.
> Meanwhile:
> • type TOOLS for the free kitchen tools list
> • type WORKSHOP for the next online clay night

Also add `tools` as a **DM keyword** on flow 1, so people who type it in a DM get the guide too.

## Flow 4: FAQ keywords in DMs

| Keyword | Reply |
|---|---|
| `WORKSHOP` | Online hand-building workshops, 6 people per group, Thursday evenings (Lisbon time). Reply with your time zone and I'll send the next date. |
| `KILN` | No kiln needed to start. Air-dry clay works for everything in the guide. For real stoneware, many local studios fire pieces for a small fee; ask at one near you. |
| `CRACK` | Send a photo of the crack and tell me how long it dried. Nine times out of ten it dried too fast: cover it loosely with a damp towel overnight next time. |

Keep these short. Real questions still get a real answer from you.

## Test before you post

- [ ] From a second account, comment TOOLS on a reel: the public reply appears, the opening DM arrives, the button sends the link, the link opens.
- [ ] Send a first DM from the second account: the welcome arrives once, not twice.
- [ ] Your privacy policy names ManyChat as a tool you use to answer messages.
- [ ] Captions say plainly what people get: "Comment TOOLS and I'll DM you the free kitchen tools list."
