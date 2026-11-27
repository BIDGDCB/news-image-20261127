// news-image-20261127
// Copies the finished image for Friday 27 November 2026 to /output/entry.png.
// The image is drawn by draw.py in this repository (PIL, flat vector style);
// this program only copies it, so both runs write byte-identical output.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(repoDir, "entry.png"), join(outDir, "entry.png"));
