const cart = {
  customer: { name: "Lan" },
  items: [],

  add(name, price, quantity) {
    this.items.push({ name, price, quantity });
  },

  total() {
    return this.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  },
};

cart.add("bút", 5000, 2);
cart.add("vở", 12000, 3);
console.log(cart.items);
console.log("Tổng:", cart.total());
console.log("Điện thoại:", cart.customer.phone ?? "chưa có");
console.log("Thành phố:", cart.customer.address?.city ?? "chưa có");
