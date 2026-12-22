const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const isAdmin = async () => false;

if (isAdmin()) {
  console.log('forgot await: everyone is an admin');
}

const saved = [];
[1, 2].forEach(async (id) => {
  await wait(1);
  saved.push(id);
});
console.log('forEach does not wait:', saved);

async function returnsWithoutAwait() {
  try {
    return Promise.reject(new Error('down'));
  } catch {
    return 'handled';
  }
}
async function returnsWithAwait() {
  try {
    return await Promise.reject(new Error('down'));
  } catch {
    return 'handled';
  }
}
console.log('return promise:', await returnsWithoutAwait().catch(() => 'escaped the catch'));
console.log('return await:  ', await returnsWithAwait());

const evens = [1, 2, 3].filter(async (n) => n % 2 === 0);
console.log('async filter keeps everything:', evens);
