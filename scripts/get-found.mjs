// npm run get-found [path/to/brand.yaml]
// Prints the "get found" launch checklist (docs/get-found.md) filled in with
// the brand's own name, domain, contact details and profiles, so the creator
// can copy the same details into every listing.

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { checkBrand } from "../schema/validate-brand.mjs";

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const file = process.argv[2] ?? join(root, "brand", "brand.yaml");
const schema = JSON.parse(readFileSync(join(root, "schema", "brand.schema.json"), "utf8"));
const result = checkBrand(readFileSync(file, "utf8"), schema);
if (!result.ok) {
  console.error("✖ brand/brand.yaml needs fixing first. Run `npm run brand:check`.");
  process.exit(1);
}

const b = result.brand;
const c = b.contact ?? {};
const name = c.name ?? b.brand.name;
const domain = b.site?.domain ?? (b.socials?.website ? new URL(b.socials.website).hostname : "");
const site = domain ? `https://${domain}` : "(no site.domain yet)";
const city = [c.address?.street, c.address?.postcode, c.address?.city, c.address?.region, c.address?.country].filter(Boolean).join(", ");
const place = Boolean(c.address || c.service_area);
const box = (text) => console.log(`  [ ] ${text}`);
const line = (label, value) => value && console.log(`      ${label.padEnd(9)} ${value}`);

console.log(`\nGet found: launch checklist for ${name}\n`);
console.log("Use these exact details everywhere (same spelling, same order):");
line("Name", name);
line("Website", site);
line("Email", c.email);
line("Phone", c.phone);
line("Address", city);
line("Serves", c.service_area);
line("Hours", c.hours?.join(", "));
if (!b.contact) console.log("      (no contact block in brand.yaml: add one with /brand-intake if you want Google to show it)");

console.log("\n1. Search engines");
box(`Google Search Console: add ${site} and submit ${site}/sitemap.xml (docs/search-console.md)`);
box("Bing Webmaster Tools: My Sites → Import, pick the site from Search Console; check the sitemap is listed");
box(`Rich Results Test on ${site}/ and ${site}/contact/: the ${place ? "LocalBusiness" : b.contact ? "Person" : "Organization"} item has no errors`);

console.log("\n2. Maps and local listings");
if (place) {
  box(`Google Business Profile for "${name}"${c.address?.street ? " with the address above" : ", as a service-area business (hide the address)"}`);
  box(`Apple Business Connect: claim "${name}" on Apple Maps with the same details`);
} else {
  console.log("      Skipped: Google Business Profile needs a place customers visit or an area you travel to.");
  console.log("      Online-only? Add an address or service_area to contact only if you really meet people there.");
}

console.log("\n3. Profiles that point back to the site");
for (const [k, v] of Object.entries(b.socials ?? {})) if (v && !v.includes(domain || "\0")) box(`${k}: bio link is ${site}, name is "${name}"`);

console.log("\n4. AI search");
box(`${site}/llms.txt is live (the site template makes it)`);
box("One article per long question people ask you, answered in the first paragraph (/niche-research finds them)");
box("Ask your first clients for a review on Google, in their own words");
console.log("");
