let last;
for (let i = 0; i < 20_000_000; i++) last = { i, text: 'x' };
if (last.i < 0) console.log(last);
