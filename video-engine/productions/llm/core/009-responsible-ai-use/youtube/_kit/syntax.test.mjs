import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const Syntax = require("./syntax.js");

function tokenType(line, lang, text) {
  const tokens = Syntax.tokenize(line, lang);
  const token =
    tokens.find((item) => item.text === text) ||
    tokens.find((item) => item.type === "default" && item.text.includes(text));
  assert.ok(token, `missing token ${JSON.stringify(text)} in ${lang}: ${line}`);
  return token.type;
}

function expectTokens(line, lang, expectations) {
  for (const [text, type] of expectations) {
    assert.equal(tokenType(line, lang, text), type, `${lang} token ${text}`);
  }
}

const javaLine =
  'public class Main { static int MAX_SIZE = 10; static void run(String[] args) { if (args.length > 0) return "ok"; } } // note';
expectTokens(javaLine, "java", [
  ["public", "keyword"],
  ["class", "keyword"],
  ["static", "keyword"],
  ["int", "keyword"],
  ["Main", "type"],
  ["MAX_SIZE", "constant"],
  ["10", "number"],
  ["run", "function"],
  ["String", "type"],
  ["args", "variable"],
  ["if", "control"],
  ["return", "control"],
  ["0", "number"],
  ['"ok"', "string"],
  ["// note", "comment"],
  ["{", "default"],
]);

const pythonLine = 'def main(args: list[str]): return "ok" if args else 0  # note';
expectTokens(pythonLine, "python", [
  ["def", "keyword"],
  ["main", "function"],
  ["args", "variable"],
  ["list", "type"],
  ["str", "type"],
  ["return", "control"],
  ['"ok"', "string"],
  ["if", "control"],
  ["else", "control"],
  ["0", "number"],
  ["# note", "comment"],
  [":", "default"],
]);

const pythonBuiltins = 'print(len(range(3)))';
expectTokens(pythonBuiltins, "python", [
  ["print", "function"],
  ["len", "function"],
  ["range", "function"],
  ["3", "number"],
]);
assert.ok(
  Syntax.tokenize('f"hi {name}"', "python").some(
    (token) => token.type === "string" && token.text === 'f"hi {name}"',
  ),
  "f-string prefix f must be part of the string token",
);
assert.ok(
  Syntax.tokenize('msg = rf"raw {name}"', "python").some(
    (token) => token.type === "string" && token.text === 'rf"raw {name}"',
  ),
  "rf-string prefix rf must be part of the string token",
);

const jsLine =
  'const MAX_SIZE = 42; function greet(name) { if (name) return new String("hi"); } // note';
expectTokens(jsLine, "javascript", [
  ["const", "keyword"],
  ["MAX_SIZE", "constant"],
  ["42", "number"],
  ["function", "keyword"],
  ["greet", "function"],
  ["name", "variable"],
  ["if", "control"],
  ["return", "control"],
  ["new", "keyword"],
  ["String", "type"],
  ['"hi"', "string"],
  ["// note", "comment"],
  [";", "default"],
]);

const unsafe = Syntax.highlight('<img src=x onerror="1">', "java");
assert.ok(!unsafe.includes("<img"), "HTML markup must be escaped before output");
assert.ok(unsafe.includes("&lt;"), "escaped markup must be visible as text");
assert.ok(unsafe.includes("&gt;"), "escaped markup must be visible as text");
assert.ok(Syntax.highlight("public class A {}", "java").includes('class="tok-keyword"'));
assert.ok(Syntax.highlight('System.out.println("Hello");', "java").includes('class="tok-function"'));

console.log("OK: syntax tokenizer (java, python, javascript)");
