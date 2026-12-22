// Unit tests for examples/pasted-text/pasted-text.ts (synthetic strings only).
// Run: node --test tests/pasted-text.test.mjs   (Node 22.18+ strips TypeScript types natively.)
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  PASTED_TEXT_CHAR_THRESHOLD,
  PASTED_TEXT_LINE_THRESHOLD,
  PASTED_TEXT_SEPARATOR,
  appendPendingPastedText,
  buildPastedTextLabel,
  buildPastedTextPreview,
  countPastedTextLines,
  getPastedTextSummary,
  insertPastedTextAtSelection,
  removePendingPastedText,
  shouldCapturePastedText,
} from "../examples/pasted-text/pasted-text.ts";

const lines = (n) => Array.from({ length: n }, (_, i) => `09:${String(i).padStart(2, "0")} Synthetic slot ${i}`).join("\n");

test("counts lines across LF and CRLF", () => {
  assert.equal(countPastedTextLines(""), 1);
  assert.equal(countPastedTextLines("a\nb\nc"), 3);
  assert.equal(countPastedTextLines("a\r\nb\r\nc"), 3);
});

test("capture threshold: short text stays inline, long text becomes a block", () => {
  assert.equal(shouldCapturePastedText("   \n  "), false);
  assert.equal(shouldCapturePastedText(lines(PASTED_TEXT_LINE_THRESHOLD)), false);
  assert.equal(shouldCapturePastedText(lines(PASTED_TEXT_LINE_THRESHOLD + 1)), true);
  assert.equal(shouldCapturePastedText("x".repeat(PASTED_TEXT_CHAR_THRESHOLD)), false);
  assert.equal(shouldCapturePastedText("x".repeat(PASTED_TEXT_CHAR_THRESHOLD + 1)), true);
});

test("label pluralises correctly", () => {
  assert.equal(buildPastedTextLabel("a"), "1 line · 1 char");
  assert.equal(buildPastedTextLabel("ab\ncd"), "2 lines · 5 chars");
});

test("preview limits lines and characters", () => {
  assert.equal(buildPastedTextPreview("  \n "), "Blank text");
  assert.equal(buildPastedTextPreview(lines(10)).split("\n").length, 5);
  const long = buildPastedTextPreview("y".repeat(500), { maxChars: 50 });
  assert.equal(long.length, 50);
  assert.ok(long.endsWith("…"));
});

test("summary bundles count, label and preview", () => {
  const text = lines(3);
  const s = getPastedTextSummary(text);
  assert.equal(s.lineCount, 3);
  assert.equal(s.charCount, text.length);
  assert.equal(s.label, buildPastedTextLabel(text));
  assert.equal(s.preview, text);
});

test("append joins blocks with the separator and skips empties", () => {
  const blocks = [{ id: "1", text: "first" }, { id: "2", text: "" }, { id: "3", text: "second" }];
  assert.equal(appendPendingPastedText("  ", []), "");
  assert.equal(appendPendingPastedText("", blocks), `first${PASTED_TEXT_SEPARATOR}second`);
  assert.equal(appendPendingPastedText(" note ", blocks), `note\n\nfirst${PASTED_TEXT_SEPARATOR}second`);
});

test("insert replaces the selection and moves the cursor", () => {
  assert.deepEqual(insertPastedTextAtSelection("hello world", "there", 6, 11), {
    value: "hello there",
    selectionStart: 11,
    selectionEnd: 11,
  });
  assert.equal(insertPastedTextAtSelection("ab", "X").value, "abX");
});

test("remove drops only the matching block", () => {
  const blocks = [{ id: "a", text: "1" }, { id: "b", text: "2" }];
  assert.deepEqual(removePendingPastedText(blocks, "a"), [{ id: "b", text: "2" }]);
  assert.equal(blocks.length, 2, "input is not mutated");
});
