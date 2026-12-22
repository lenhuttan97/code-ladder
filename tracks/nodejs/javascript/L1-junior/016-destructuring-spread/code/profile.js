const user = { name: "Lan", age: 20, password: "bí mật", tags: ["mới"] };

const { password, ...safe } = user;
console.log(safe);

const older = { ...user, age: user.age + 1 };
console.log(user.age, older.age);

function introduce({ name, city = "chưa rõ" }) {
  return `${name} (${city})`;
}
console.log(introduce(user));

const [first, ...others] = ["An", "Bình", "Chi"];
console.log(first, others);
