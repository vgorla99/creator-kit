// node .claude/skills/dm-autoreplies/replies-page.mjs <dm-folder> [brand.yaml]
// Turns SAVED_REPLIES.md (and SAVED_REPLIES.<lang>.md) in <dm-folder> into
// replies.html: one card per reply, tap to copy, brand colours, no outside
// requests. Self-check: node replies-page.mjs --test

import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "yaml";

/**
 * Parses one saved-replies file. Each "## Label  [/shortcut]" section is a card;
 * an optional "When: ..." line says when to send it. A section titled
 * "Under the post" holds public comment replies as "- " bullets, one card each.
 * @param {string} md
 * @returns {{ title: string, cards: { label: string, shortcut: string, when: string, text: string, public: boolean }[] }}
 */
export function parseReplies(md) {
  const title = (md.match(/^# (.+)$/m)?.[1] ?? "Replies").trim();
  const cards = [];
  for (const block of md.split(/^## /m).slice(1)) {
    const [head, ...rest] = block.split("\n");
    const shortcut = head.match(/\[(\/[^\]]+)\]/)?.[1] ?? "";
    const label = head.replace(/\[[^\]]*\]/, "").trim();
    const lines = rest.filter((l) => l.trim() !== "---");
    const whenLine = lines.find((l) => /^When:/i.test(l.trim()));
    const when = whenLine ? whenLine.trim().replace(/^When:\s*/i, "") : "";
    const body = lines.filter((l) => l !== whenLine).join("\n").trim();
    if (/^under the post/i.test(label)) {
      for (const m of body.matchAll(/^- (.+)$/gm)) cards.push({ label, shortcut: "", when, text: m[1].trim(), public: true });
    } else if (body) {
      cards.push({ label, shortcut, when, text: body, public: false });
    }
  }
  return { title, cards };
}

const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

function card(c) {
  const meta = [c.shortcut && `<code>${esc(c.shortcut)}</code>`, c.when && esc(c.when)].filter(Boolean).join(" · ");
  return `<article class="msg"><div class="top"><span class="label">${esc(c.public ? "Public reply" : c.label)}</span><span class="when">${meta}</span></div><p class="text">${esc(c.text)}</p><button class="copy" type="button">Copy</button></article>`;
}

function page(langs, brand) {
  const c = brand.visual.colors;
  const name = brand.brand.name;
  const tabs = langs.length > 1
    ? `<div class="lang" role="group" aria-label="Language">${langs.map((l, i) => `<button type="button" data-lang="${esc(l.code)}" aria-pressed="${i === 0}">${esc(l.code.toUpperCase())}</button>`).join("")}</div>`
    : "";
  const sections = langs.map((l, i) => {
    const dms = l.cards.filter((x) => !x.public).map(card).join("");
    const pub = l.cards.filter((x) => x.public).map(card).join("");
    return `<section data-lang="${esc(l.code)}"${i ? " hidden" : ""}><h2>Direct messages</h2>${dms}${pub ? `<h2>Under the post</h2>${pub}` : ""}</section>`;
  }).join("");
  return `<!doctype html>
<html lang="${esc(langs[0].code)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(name)}: DM replies</title>
<style>
:root{--bg:${c.light};--fg:${c.dark};--accent:${c.tertiary};--hi:${c.primary};--line:color-mix(in srgb,${c.dark} 15%,transparent);--card:color-mix(in srgb,${c.dark} 5%,${c.light})}
@media (prefers-color-scheme:dark){:root{--bg:${c.dark};--fg:${c.light};--line:color-mix(in srgb,${c.light} 18%,transparent);--card:color-mix(in srgb,${c.light} 7%,${c.dark})}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:560px;margin:0 auto;padding:20px 16px 48px;display:flex;flex-direction:column;gap:12px}
header{display:flex;justify-content:space-between;align-items:center;gap:12px}h1{margin:0;font-size:26px}
.hint{margin:0;opacity:.75;font-size:13px}h2{font-size:14px;text-transform:uppercase;letter-spacing:.08em;opacity:.7;margin:18px 0 6px}
section{display:flex;flex-direction:column;gap:10px}
.msg{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:8px}
.top{display:flex;justify-content:space-between;gap:8px;align-items:baseline}.label{font-weight:700}.when{font-size:12px;opacity:.75}
.text{white-space:pre-wrap;overflow-wrap:anywhere;margin:0}
.copy{align-self:flex-start;font:700 14px inherit;background:var(--accent);color:${c.light};border:0;border-radius:8px;padding:10px 18px;min-width:96px;cursor:pointer}
.copy.done{background:var(--hi);color:${c.dark}}.copy:focus-visible,.lang button:focus-visible{outline:3px solid var(--hi);outline-offset:2px}
.lang{display:flex;border:1.5px solid var(--fg);border-radius:999px;overflow:hidden}.lang button{font:700 13px inherit;padding:8px 14px;border:0;background:transparent;color:var(--fg);cursor:pointer}
.lang button[aria-pressed="true"]{background:var(--fg);color:var(--bg)}
</style></head><body><div class="wrap">
<header><h1>${esc(name)} replies</h1>${tabs}</header>
<p class="hint">Tap Copy, then paste it into the DM or the comment.</p>
${sections}
</div><script>
document.addEventListener("click", async (e) => {
  const b = e.target.closest(".copy");
  if (b) {
    await navigator.clipboard.writeText(b.previousElementSibling.textContent);
    b.textContent = "Copied ✓"; b.classList.add("done");
    setTimeout(() => { b.textContent = "Copy"; b.classList.remove("done"); }, 1500);
  }
  const t = e.target.closest(".lang button");
  if (t) {
    document.querySelectorAll(".lang button").forEach((x) => x.setAttribute("aria-pressed", String(x === t)));
    document.querySelectorAll("section[data-lang]").forEach((s) => { s.hidden = s.dataset.lang !== t.dataset.lang; });
    document.documentElement.lang = t.dataset.lang;
  }
});
</script></body></html>
`;
}

function selfTest() {
  const md = "# T\n\n## Free guide  [/tools]\nWhen: they commented TOOLS\n\nHi!\nLink\n\n---\n\n## Under the post\n- Sent you a DM\n- Check Requests\n";
  const { title, cards } = parseReplies(md);
  const ok = title === "T" && cards.length === 3 && cards[0].shortcut === "/tools" && cards[0].when === "they commented TOOLS"
    && cards[0].text === "Hi!\nLink" && cards[1].public && cards[2].text === "Check Requests";
  console.log(ok ? "✔ replies-page self-test passed" : `✖ self-test failed: ${JSON.stringify(cards)}`);
  process.exit(ok ? 0 : 1);
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  if (process.argv[2] === "--test") selfTest();
  const dir = process.argv[2];
  if (!dir) {
    console.error("Usage: node .claude/skills/dm-autoreplies/replies-page.mjs <dm-folder> [brand.yaml]");
    process.exit(1);
  }
  const repo = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
  const brand = parse(readFileSync(process.argv[3] ?? join(repo, "brand", "brand.yaml"), "utf8"));
  const files = readdirSync(dir).filter((f) => /^SAVED_REPLIES(\.[a-z]{2,3}(-[A-Z]{2})?)?\.md$/.test(f)).sort();
  if (!files.length) {
    console.error(`No SAVED_REPLIES*.md in ${dir}. Write the replies first.`);
    process.exit(1);
  }
  const main = brand.brand.language ?? "en";
  const langs = files
    .map((f) => ({ code: f.match(/^SAVED_REPLIES\.(.+)\.md$/)?.[1] ?? main, ...parseReplies(readFileSync(join(dir, f), "utf8")) }))
    .sort((a, b) => (a.code === main ? -1 : b.code === main ? 1 : 0));
  writeFileSync(join(dir, "replies.html"), page(langs, brand));
  console.log(`✔ ${join(dir, "replies.html")}: ${langs.map((l) => `${l.code} ${l.cards.length} replies`).join(", ")}`);
}
