function fetchUser(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id <= 0) {
        reject(new Error(`no user ${id}`));
      } else {
        resolve({ id, name: 'Lan' });
      }
    }, 5);
  });
}

const promise = fetchUser(7);
console.log('right now:', promise);

fetchUser(7)
  .then((user) => user.name.toUpperCase())
  .then((name) => {
    console.log('then:', name);
    return fetchUser(-1);
  })
  .then(() => console.log('skipped'))
  .catch((error) => console.log('catch:', error.message))
  .finally(() => console.log('finally'));
