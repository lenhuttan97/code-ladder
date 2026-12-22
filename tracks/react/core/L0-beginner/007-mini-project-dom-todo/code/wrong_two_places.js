let count = 0;

const form = document.querySelector("#add-form");
const input = document.querySelector("#new-task");
const list = document.querySelector("#tasks");
const left = document.querySelector("#left");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const item = document.createElement("li");
  item.textContent = input.value;

  const removeButton = document.createElement("button");
  removeButton.type = "button";
  removeButton.textContent = "Xóa";
  removeButton.addEventListener("click", () => {
    item.remove();
  });
  item.append(removeButton);
  list.append(item);

  count += 1;
  left.textContent = `Còn ${count} việc`;
  input.value = "";
});
