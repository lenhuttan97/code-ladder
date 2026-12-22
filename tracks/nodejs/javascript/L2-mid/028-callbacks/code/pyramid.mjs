const later = (value, callback) => setTimeout(() => callback(null, value), 5);

const getUser = (id, callback) => later({ id, name: 'Lan' }, callback);
const getOrders = (user, callback) => later([{ id: 'DH-1', owner: user.name }], callback);
const getItems = (order, callback) => later([`trà của ${order.owner}`], callback);

getUser(1, (userError, user) => {
  if (userError) {
    console.log(userError);
  } else {
    getOrders(user, (ordersError, orders) => {
      if (ordersError) {
        console.log(ordersError);
      } else {
        getItems(orders[0], (itemsError, items) => {
          if (itemsError) {
            console.log(itemsError);
          } else {
            console.log(items);
          }
        });
      }
    });
  }
});
