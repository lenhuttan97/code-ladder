export async function sumInSlices(numbers, sliceSize = 10_000) {
  let total = 0;
  for (let i = 0; i < numbers.length; i += sliceSize) {
    for (const n of numbers.slice(i, i + sliceSize)) total += n;
    await new Promise(setImmediate);
  }
  return total;
}

const numbers = Array.from({ length: 200_000 }, (_, i) => i);
let otherWork = 0;
const timer = setInterval(() => otherWork++, 0);
const total = await sumInSlices(numbers);
clearInterval(timer);
console.log(total, '| other work ran in between:', otherWork > 0);
