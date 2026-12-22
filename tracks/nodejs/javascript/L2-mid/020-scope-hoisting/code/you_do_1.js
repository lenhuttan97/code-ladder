const status = 'ready';

function report() {
  const status = 'working';
  return status;
}

console.log(report(), status);
