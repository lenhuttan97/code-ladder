const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

await later('user')
  .then((user) => {
    later(`${user} orders`);
  })
  .then((orders) => console.log('forgot return:', orders));

await Promise.reject(new Error('down'))
  .catch((error) => console.log('logged:', error.message))
  .then(() => console.log('the chain continues as if nothing failed'));

let runs = 0;
const promise = new Promise((resolve) => {
  runs += 1;
  resolve('done');
});
await promise;
await promise;
console.log('executor runs:', runs);

const single = new Promise((resolve, reject) => {
  resolve('first');
  resolve('second');
  reject(new Error('third'));
});
console.log('settles once:', await single);

process.once('unhandledRejection', (error) => console.log('nobody caught:', error.message));
Promise.reject(new Error('lost'));
await later();
