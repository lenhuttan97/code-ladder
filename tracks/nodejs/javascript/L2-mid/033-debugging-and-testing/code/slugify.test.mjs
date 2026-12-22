import assert from 'node:assert/strict';
import { test } from 'node:test';
import { slugify } from './slugify.mjs';

const cases = [
  ['Hello World', 'hello-world'],
  ['  many   spaces  ', 'many-spaces'],
  ['C++ & Java!', 'c-java'],
  ['', ''],
];

for (const [title, expected] of cases) {
  test(`slugify(${JSON.stringify(title)})`, () => {
    assert.equal(slugify(title), expected);
  });
}
