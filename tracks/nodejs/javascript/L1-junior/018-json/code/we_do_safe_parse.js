function loadScores(text) {
  try {
    const data = JSON.parse(text);
    return Array.isArray(data) ? data : [];
  } catch (error) {
    return [];
  }
}

console.log(loadScores("[8, 9]"));
console.log(loadScores("[8, 9"));
console.log(loadScores('{"a": 1}'));
