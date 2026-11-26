// news-image-20261126 — entrypoint (Node 22, stdlib only).
//
// Runs the deterministic PIL renderer (compose.py) in this repo, checks the
// PNG it produces, and copies it to /output/entry.png. No network, no clock,
// no randomness anywhere in this path: the photo assets are fixed files in
// assets/ and the slate is frozen in stories.py, so two runs are identical.

import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function repoRoot(): string {
  return dirname(fileURLToPath(import.meta.url));
}

function sha256Hex(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

function checkPng(path: string): void {
  const bytes = readFileSync(path);
  if (bytes.length > MAX_BYTES) {
    throw new Error(
      `entry.png is ${bytes.length} bytes, over the 1 MiB cap`,
    );
  }
  if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png does not start with the PNG signature");
  }
  // IHDR: width at bytes 16-19, height at 20-23, big-endian.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(
      `entry.png is ${width}x${height}, expected 1024x1024`,
    );
  }
}

function main(): void {
  const root = repoRoot();
  const localEntry = join(root, "entry.png");

  // Rebuild the image from the frozen slate + fixed assets.
  execFileSync("python3", [join(root, "compose.py")], {
    cwd: root,
    stdio: "inherit",
  });

  if (!existsSync(localEntry)) {
    throw new Error("compose.py did not produce entry.png");
  }
  checkPng(localEntry);

  // Destination: explicit argv path, else MAKEFUN_OUTPUT_DIR, else /output.
  const destDir =
    process.argv[2] ??
    process.env.MAKEFUN_OUTPUT_DIR ??
    "/output";
  const dest = destDir.endsWith("entry.png")
    ? resolve(destDir)
    : join(resolve(destDir), "entry.png");
  mkdirSync(dirname(dest), { recursive: true });
  copyFileSync(localEntry, dest);

  // The copy must be byte-identical to what the renderer wrote.
  const sourceHash = sha256Hex(localEntry);
  const destHash = sha256Hex(dest);
  if (sourceHash !== destHash) {
    throw new Error("copied entry.png differs from the rendered file");
  }
  const size = statSync(dest).size;
  console.log(`entry.png: ${size} bytes, sha256 ${destHash}`);
  console.log(`wrote ${dest}`);
}

main();
