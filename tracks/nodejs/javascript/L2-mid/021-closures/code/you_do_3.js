function createIdGenerator(prefix) {
  let next = 1;
  return () => {
    const id = `${prefix}-${String(next).padStart(3, '0')}`;
    next += 1;
    return id;
  };
}

const nextOrderId = createIdGenerator('DH');
const nextUserId = createIdGenerator('KH');
console.log(nextOrderId(), nextOrderId(), nextUserId());
