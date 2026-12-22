const rows = [["A", 9], ["B", 9], ["C", 7]];
for (const [name, score] of rows) {
  const higher = rows.filter(([, other]) => other > score).length;
  console.log(higher + 1, name);
}
