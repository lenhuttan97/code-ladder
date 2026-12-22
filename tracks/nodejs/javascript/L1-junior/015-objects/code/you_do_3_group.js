const people = [
  { name: "Lan", city: "Huế" },
  { name: "Minh", city: "Vinh" },
  { name: "Hoa", city: "Huế" },
];
const byCity = {};
for (const person of people) {
  byCity[person.city] ??= [];
  byCity[person.city].push(person.name);
}
console.log(byCity);
