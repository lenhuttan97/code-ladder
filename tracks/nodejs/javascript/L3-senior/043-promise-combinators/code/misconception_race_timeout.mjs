let finished = false;

function slowSave() {
  return new Promise((resolve) => setTimeout(() => { finished = true; resolve(); }, 60));
}
const timeout = new Promise((_, reject) => setTimeout(reject, 20, new Error('too slow')));

await Promise.race([slowSave(), timeout]).catch((error) => console.log(error.message, '| saved:', finished));
await new Promise((resolve) => setTimeout(resolve, 80));
console.log('a moment later | saved:', finished);
