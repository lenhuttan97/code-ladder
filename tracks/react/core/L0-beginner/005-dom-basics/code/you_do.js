const absent = document.querySelectorAll(".absent");
document.querySelector("#summary").textContent = `Vắng ${absent.length} bạn`;

for (const student of absent) {
  student.textContent = `${student.textContent} (vắng)`;
}

const newStudent = document.createElement("li");
newStudent.textContent = "Em";
document.querySelector("#students").prepend(newStudent);
