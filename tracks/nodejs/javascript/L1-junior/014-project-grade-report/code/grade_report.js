const students = [
  ["Lan", [9, 8, 8]],
  ["Minh", [5, 4, 5]],
  ["Hoa", [10, 9, 7]],
  ["Tú", []],
];

function average(scores) {
  if (scores.length === 0) {
    return 0;
  }
  return scores.reduce((sum, score) => sum + score, 0) / scores.length;
}

function rank(rows) {
  return rows
    .map(([name, scores]) => [name, average(scores)])
    .sort((a, b) => b[1] - a[1]);
}

function format(rows) {
  return rows
    .map(([name, score], index) => `${index + 1}. ${name.padEnd(6)}${score.toFixed(1)}`)
    .join("\n");
}

function needHelp(rows) {
  return rows.filter(([name, score]) => score < 5).map(([name]) => name);
}

const ranking = rank(students);
console.log(format(ranking));
console.log("Cần giúp thêm:", needHelp(ranking).join(", "));
