function grade(score) {
  if (score >= 8) return "Giỏi";
  if (score >= 6.5) return "Khá";
  if (score >= 5) return "Trung bình";
  return "Yếu";
}

console.log([8.7, 6.5, 4.9].map(grade));
