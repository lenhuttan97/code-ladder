const succeed = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

console.log('all:       ', await Promise.all([succeed('slow', 20), succeed('fast', 1)]));

await Promise.all([succeed('a', 20), fail('b is down', 1)]).catch((error) => console.log('all fails: ', error.message));

const settled = await Promise.allSettled([succeed('a', 1), fail('b is down', 1)]);
console.log('allSettled:', settled.map((result) => result.value ?? result.reason.message));

console.log('any:       ', await Promise.any([fail('mirror 1', 1), succeed('mirror 2', 5)]));
console.log('race:      ', await Promise.race([succeed('slow', 20), succeed('fast', 1)]));
