// news-image-20261126 — entrypoint (Node 22, stdlib only).
//
// Copies the shipped front page (entry.png, beside this file) to the
// grader's output directory, after checking it is a well-formed PNG inside
// the competition limits. The grader mounts the repo read-only, so this
// entrypoint never re-renders and never writes into the repo: no python3,
// no repo writes, no network, no clock, no randomness.

import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function sha256Hex(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

function checkPng(bytes: Buffer): void {
  if (bytes.length < 33) {
    throw new Error("entry.png is too short to be a PNG");
  }
  if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png does not start with the PNG signature");
  }
  if (bytes.length > MAX_BYTES) {
    throw new Error(
      `entry.png is ${bytes.length} bytes, over the 1 MiB cap`,
    );
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk");
  }
  // IHDR: width at bytes 16-19, height at 20-23, big-endian.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(
      `entry.png is ${width}x${height}, expected 1024x1024`,
    );
  }
  console.log(`entry.png OK: ${width}x${height}, ${bytes.length} bytes`);
}

function main(): void {
  const root = dirname(fileURLToPath(import.meta.url));
  const localEntry = join(root, "entry.png");

  // Read the shipped image; never re-render, never write to the repo.
  const picture = readFileSync(localEntry);
  checkPng(picture);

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

  // The copy must be byte-identical to the shipped file.
  const sourceHash = sha256Hex(picture);
  const destHash = sha256Hex(readFileSync(dest));
  if (sourceHash !== destHash) {
    throw new Error("copied entry.png differs from the shipped file");
  }
  const size = statSync(dest).size;
  console.log(`entry.png: ${size} bytes, sha256 ${destHash}`);
  console.log(`wrote ${dest}`);
}

main();
