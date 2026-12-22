import { readFileSync } from 'node:fs';
import { parseLines, render, summarise } from './logReport.mjs';

const text = readFileSync(new URL('./sample.log', import.meta.url), 'utf8');
console.log(render(summarise(parseLines(text))));
