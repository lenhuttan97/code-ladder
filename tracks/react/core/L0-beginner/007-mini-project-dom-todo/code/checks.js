const text = (page, selector) => page.querySelector(selector).textContent;
const items = (page) => [...page.querySelectorAll("#tasks label")].map((el) => el.textContent.trim());

function add(page, value) {
  page.querySelector("#new-task").value = value;
  page.querySelector("#add-form button").click();
}

check("todo.html", 800, (page, win, equal) => {
  equal("empty", text(page, "#left"), "Còn 0 việc");
  add(page, "Học HTML");
  add(page, "Học CSS");
  add(page, "   ");
  equal("added", [items(page), text(page, "#left")], [["Học HTML", "Học CSS"], "Còn 2 việc"]);
  equal("input is cleared", page.querySelector("#new-task").value.trim(), "");
  page.querySelector("#tasks input").click();
  equal("done", [text(page, ".done").trim(), text(page, "#left")], ["Học HTML", "Còn 1 việc"]);
  page.querySelector("#tasks button").click();
  equal("removed", [items(page), text(page, "#left")], [["Học CSS"], "Còn 1 việc"]);
  add(page, "<b>đậm</b>");
  equal("text stays text", page.querySelectorAll("#tasks b").length, 0);
});

check("todo.html", 800, (page, win, equal) => {
  add(page, "Học HTML");
  const before = page.querySelector("#tasks input");
  before.focus();
  before.click();
  equal("render replaced the checkbox and focus is lost", [before.isConnected, page.activeElement === page.querySelector("#tasks input")], [false, false]);
});

check("wrong_two_places.html", 800, (page, win, equal) => {
  add(page, "Học HTML");
  add(page, "Học CSS");
  page.querySelector("#tasks button").click();
  equal("one item, but the page says two", [page.querySelectorAll("#tasks li").length, text(page, "#left")], [1, "Còn 2 việc"]);
});

check("you_do_filter.html", 800, (page, win, equal) => {
  add(page, "Học HTML");
  add(page, "Học CSS");
  page.querySelector("#tasks input").click();
  page.querySelector("#hide-done").click();
  equal("only open tasks", [items(page), text(page, "#hide-done"), text(page, "#left")], [["Học CSS"], "Hiện tất cả", "Còn 1 việc"]);
  page.querySelector("#hide-done").click();
  equal("all again", items(page), ["Học HTML", "Học CSS"]);
});
