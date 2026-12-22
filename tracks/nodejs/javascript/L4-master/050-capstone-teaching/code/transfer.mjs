const log = [];
async function pay() {
  log.push('pay starts');
  await null;
  log.push('pay ends');
}

pay();
log.push('next customer');
await null;
console.log(log.join(' -> '));
