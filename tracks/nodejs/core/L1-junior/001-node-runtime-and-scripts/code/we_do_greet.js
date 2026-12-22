const args = process.argv.slice(2);
const upper = args.includes("--upper");
const name = args.find((arg) => !arg.startsWith("--")) ?? "bạn";

const greeting = `Xin chào ${name}!`;
console.log(upper ? greeting.toUpperCase() : greeting);
