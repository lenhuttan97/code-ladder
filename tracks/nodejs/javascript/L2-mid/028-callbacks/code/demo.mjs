function fetchUser(id, callback) {
  setTimeout(() => {
    if (id <= 0) {
      callback(new Error(`no user ${id}`));
      return;
    }
    callback(null, { id, name: 'Lan' });
  }, 10);
}

console.log('1. ask');
fetchUser(7, (error, user) => {
  console.log('3. answer:', user.name);
  fetchUser(-1, (secondError) => {
    console.log('4. failed:', secondError.message);
  });
});
console.log('2. keep working');
