const nextTurn = () => new Promise((resolve) => setImmediate(resolve));

async function sumInPieces(count, pieceSize) {
  let total = 0;
  for (let n = 1; n <= count; n += 1) {
    total += n;
    if (n % pieceSize === 0) {
      await nextTurn();
    }
  }
  return total;
}

let ticks = 0;
const timer = setInterval(() => (ticks += 1), 1);
const total = await sumInPieces(3_000_000, 1_000);
clearInterval(timer);
console.log(total, 'the timer kept running:', ticks > 0);
