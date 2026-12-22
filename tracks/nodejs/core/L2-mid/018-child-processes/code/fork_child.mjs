// module: started by fork.mjs
process.on('message', ({ from, to }) => {
  let total = 0;
  for (let n = from; n <= to; n += 1) {
    total += n;
  }
  process.send({ total });
  process.disconnect();
});
