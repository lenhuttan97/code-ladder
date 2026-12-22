const user = { name: "Lan", age: 20, password: "x" };
console.log(JSON.stringify(user, ["name", "age"]));
