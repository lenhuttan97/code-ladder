const texts = (page, selector) => [...page.querySelectorAll(selector)].map((el) => el.textContent.trim());

check("demo.html", 800, (page, win, equal) => {
  equal("title", page.title, "Quán Nắng");
  equal("one h1", texts(page, "h1"), ["Quán Nắng"]);
  equal("h2", texts(page, "h2"), ["Menu", "Đặt bàn"]);
  equal("links reach an element", [...page.querySelectorAll("nav a")].map((a) => page.querySelector(a.getAttribute("href")) !== null), [true, true]);
  equal("image loaded", page.querySelector("img").naturalWidth > 0, true);
  equal("labels", [...page.querySelectorAll("label")].map((label) => label.control.name), ["name", "guests"]);
  equal("empty name is rejected", page.querySelector("form").checkValidity(), false);
  page.querySelector("#name").value = "Lan";
  equal("filled form is accepted", page.querySelector("form").checkValidity(), true);
});

check("we_do.html", 800, (page, win, equal) => {
  equal("steps", page.querySelectorAll("ol > li").length, 3);
  equal("link text", texts(page, "a"), ["bài viết về trà"]);
});

check("you_do.html", 800, (page, win, equal) => {
  equal("labels", [...page.querySelectorAll("label")].map((label) => label.control.name), ["email", "noi-dung"]);
  page.querySelector("#email").value = "lan";
  equal("bad email is rejected", page.querySelector("#email").checkValidity(), false);
});

check("broken_label.html", 800, (page, win, equal) => {
  equal("label has no input", page.querySelector("label").control, null);
});

check("broken_no_name.html", 800, (page, win, equal) => {
  equal("submitted data", [...new win.FormData(page.querySelector("form"))], [["item", "Trà"]]);
});

check("broken_unclosed.html", 800, (page, win, equal) => {
  equal("bold leaks into the next paragraph", texts(page, "strong"), ["8 giờ đến 22 giờ.", "Nghỉ thứ Hai."]);
});
