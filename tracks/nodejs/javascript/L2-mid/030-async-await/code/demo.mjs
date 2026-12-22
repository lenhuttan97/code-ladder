const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));

const getUser = (id) => (id > 0 ? later({ id, name: 'Lan' }) : Promise.reject(new Error(`no user ${id}`)));
const getOrders = (user) => later([{ id: 'DH-1', owner: user.name }]);

async function describeOrders(id) {
  try {
    const user = await getUser(id);
    const orders = await getOrders(user);
    return `${user.name} có ${orders.length} đơn`;
  } catch (error) {
    return `không tải được: ${error.message}`;
  }
}

console.log(await describeOrders(1));
console.log(await describeOrders(-1));
console.log('without await:', describeOrders(1));
