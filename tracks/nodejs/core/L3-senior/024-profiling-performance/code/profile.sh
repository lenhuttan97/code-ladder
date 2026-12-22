folder="$(mktemp -d)"
trap 'rm -rf "$folder"' EXIT
node --cpu-prof --cpu-prof-dir="$folder" samples/slow_app.mjs
node --input-type=module -e "
import { readFileSync } from 'node:fs';
import { topFunctions } from './top_functions.mjs';
const profile = JSON.parse(readFileSync('$(ls "$folder"/*.cpuprofile)', 'utf8'));
const top = topFunctions(profile, 2).map((f) => f.name);
console.log('search code is on top:', top.some((name) => ['findCustomer', 'find', '(anonymous)'].includes(name)));
"
