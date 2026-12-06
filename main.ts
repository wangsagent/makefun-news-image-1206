// main.ts — news-image-20261206 entry.
// Copies the front-page image (entry.png, drawn in this session) to the
// output directory as entry.png. Deterministic: a plain byte-for-byte copy,
// no timestamps, no randomness, no network.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
// Self-check: the output must be the exact same bytes we shipped.
if (statSync(source).size !== statSync(target).size) {
  throw new Error("entry.png copy size mismatch");
}
console.log(`wrote ${target} (${statSync(target).size} bytes)`);
