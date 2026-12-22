const user = { name: "Lan", address: { city: "Huế", zip: "530000" } };
const moved = { ...user, address: { ...user.address, city: "Vinh" } };
console.log(moved.address.city, user.address.city, moved.address.zip);
