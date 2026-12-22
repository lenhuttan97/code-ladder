const text = (page, selector) => page.querySelector(selector).textContent;

function type(page, win, selector, value) {
  page.querySelector(selector).value = value;
  page.querySelector(selector).dispatchEvent(new win.Event("input", { bubbles: true }));
}

check("demo.html", 800, (page, win, equal) => {
  const submit = page.querySelector("#order button");
  submit.click();
  equal("empty order", text(page, "#message"), "Cần tên và ít nhất một ly.");
  page.querySelector("#add").click();
  page.querySelector("#add").click();
  equal("count", text(page, "#count"), "2");
  type(page, win, "#name", "Lan");
  equal("hint", text(page, "#hint"), "3 ký tự");
  submit.click();
  equal("order", text(page, "#message"), "Lan đã đặt 2 ly.");
});

check("we_do.html", 800, (page, win, equal) => {
  type(page, win, "#price", "20000");
  equal("total follows the input", text(page, "#total"), "60000");
  page.querySelector("#reset").click();
  equal("reset", [page.querySelector("#price").value, text(page, "#total")], ["30000", "90000"]);
});

check("you_do.html", 800, (page, win, equal) => {
  page.querySelectorAll(".vote")[1].click();
  equal("chosen", text(page, "#chosen"), "Bạn chọn Cà phê");
});

check("broken_called.html", 800, (page, win, equal) => {
  equal("runs on load", win.logs, ["Xin chào"]);
  page.querySelector("#hello").click();
  equal("click does nothing", win.logs, ["Xin chào"]);
});

check("broken_reload.html", 800, async (page, win, equal, frame) => {
  page.querySelector("button").click();
  await wait(500);
  equal("page reloaded with the data in the address", frame.contentWindow.location.search, "?name=Lan");
  equal("message is gone", text(frame.contentDocument, "#message"), "");
});

check("broken_stale_value.html", 800, (page, win, equal) => {
  page.querySelector("#name").value = "Lan";
  page.querySelector("#hello").click();
  equal("old value", text(page, "#message"), "Chào !");
});
