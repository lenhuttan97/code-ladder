const user = { name: "Lan", tags: ["mới"] };
const copy = { ...user };
copy.tags.push("vip");
console.log(user.tags);
