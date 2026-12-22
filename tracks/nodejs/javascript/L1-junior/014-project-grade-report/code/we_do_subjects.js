function subjectAverages(subjects, table) {
  return subjects.map((subject, i) => {
    const column = table.map((scores) => scores[i]);
    const total = column.reduce((sum, score) => sum + score, 0);
    return `${subject}: ${(total / column.length).toFixed(1)}`;
  });
}

const table = [
  [9, 8, 8],
  [5, 4, 5],
  [10, 9, 7],
];
console.log(subjectAverages(["Toán", "Văn", "Anh"], table).join("\n"));
