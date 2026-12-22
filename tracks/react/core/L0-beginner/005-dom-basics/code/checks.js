const texts = (page, selector) => [...page.querySelectorAll(selector)].map((el) => el.textContent);

check("demo.html", 800, (page, win, equal) => {
  equal("console", win.logs, ["Menu", "3", "Trà", "Cà phê", "Nước cam", "2"]);
  equal("title", texts(page, "h1"), ["Menu hôm nay"]);
  equal("menu", texts(page, "#menu li"), ["Cà phê", "Nước cam"]);
  equal("sold out", texts(page, ".sold-out"), ["Cà phê"]);
});

check("we_do.html", 800, (page, win, equal) => {
  equal("prices", texts(page, "#prices li"), ["Trà: 30000 đ", "Cà phê: 25000 đ", "Nước cam: 40000 đ"]);
  equal("count", texts(page, "#count"), ["Có 3 món"]);
});

check("you_do.html", 800, (page, win, equal) => {
  equal("students", texts(page, "#students li"), ["Em", "An", "Bình (vắng)", "Chi", "Dũng (vắng)"]);
  equal("summary", texts(page, "#summary"), ["Vắng 2 bạn"]);
});

check("broken_too_early.html", 800, (page, win, equal) => {
  equal("error", win.logs, ["Uncaught TypeError: Cannot set properties of null (setting 'textContent')"]);
});

check("broken_list.html", 800, (page, win, equal) => {
  equal("error", win.logs, ["Uncaught TypeError: Cannot read properties of undefined (reading 'add')"]);
});

check("broken_inner_html.html", 800, async (page, win, equal) => {
  await wait(300);
  equal("the text ran as code", win.logs, ["code lạ đã chạy"]);
  equal("only innerHTML created an image", [page.querySelectorAll("#unsafe img").length, page.querySelectorAll("#safe img").length], [1, 0]);
});
