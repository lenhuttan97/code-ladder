let tasks = [];
let nextId = 1;

const form = document.querySelector("#add-form");
const input = document.querySelector("#new-task");
const list = document.querySelector("#tasks");
const left = document.querySelector("#left");

function addTask(text) {
  tasks = [...tasks, { id: nextId, text, done: false }];
  nextId += 1;
  render();
}

function toggleTask(id) {
  tasks = tasks.map((task) => (task.id === id ? { ...task, done: !task.done } : task));
  render();
}

function removeTask(id) {
  tasks = tasks.filter((task) => task.id !== id);
  render();
}

function createItem(task) {
  const item = document.createElement("li");

  const label = document.createElement("label");
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  checkbox.checked = task.done;
  checkbox.addEventListener("change", () => toggleTask(task.id));
  label.append(checkbox, ` ${task.text}`);
  label.classList.toggle("done", task.done);

  const removeButton = document.createElement("button");
  removeButton.type = "button";
  removeButton.textContent = "Xóa";
  removeButton.setAttribute("aria-label", `Xóa ${task.text}`);
  removeButton.addEventListener("click", () => removeTask(task.id));

  item.append(label, removeButton);
  return item;
}

function render() {
  list.replaceChildren(...tasks.map(createItem));
  left.textContent = `Còn ${tasks.filter((task) => !task.done).length} việc`;
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (text === "") return;
  addTask(text);
  input.value = "";
});

render();
