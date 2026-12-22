const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

const getUser = (id) => later({ id, name: 'Lan' });
const getOrders = (user) => later([{ id: 'DH-1', owner: user.name }]);
const getItems = (order) => later([`trà của ${order.owner}`]);

getUser(1)
  .then((user) => getOrders(user))
  .then((orders) => getItems(orders[0]))
  .then((items) => console.log(items))
  .catch((error) => console.log('any step failed:', error));
