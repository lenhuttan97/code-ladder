const color = (page, win, selector) => win.getComputedStyle(page.querySelector(selector)).color;

check("demo.html", 800, (page, win, equal) => {
  const cards = [...page.querySelectorAll(".card")];
  equal("card widths", cards.map((card) => card.offsetWidth), [240, 240]);
  equal("price color", color(page, win, ".price"), "rgb(138, 67, 18)");
  equal("plain paragraph inherits from body", color(page, win, "body > p"), "rgb(43, 43, 43)");
  equal("gap between cards", cards[1].offsetTop - (cards[0].offsetTop + cards[0].offsetHeight), 12);
});

check("box_model.html", 800, (page, win, equal) => {
  equal("default box", page.querySelector("#mac-dinh").offsetWidth, 250);
  equal("border-box", page.querySelector("#border-box").offsetWidth, 200);
});

check("cascade.html", 800, (page, win, equal) => {
  equal("id beats class", color(page, win, "#tra"), "rgb(0, 128, 0)");
  equal("class beats tag", color(page, win, ".price:not(#tra)"), "rgb(0, 0, 255)");
  equal("tag", color(page, win, "p:not([class])"), "rgb(255, 0, 0)");
  equal("later rule wins", color(page, win, ".note"), "rgb(128, 0, 128)");
  equal("color is inherited", color(page, win, "li"), "rgb(0, 128, 128)");
  equal("border is not", win.getComputedStyle(page.querySelector("li")).borderTopWidth, "0px");
});

check("we_do.html", 800, (page, win, equal) => {
  const badge = win.getComputedStyle(page.querySelector(".badge"));
  equal("badge", [badge.color, badge.backgroundColor, badge.paddingLeft], ["rgb(255, 255, 255)", "rgb(31, 111, 67)", "8px"]);
});

check("you_do.html", 800, (page, win, equal) => {
  const [plain, primary] = [...page.querySelectorAll(".btn")].map((el) => win.getComputedStyle(el));
  equal("backgrounds", [plain.backgroundColor, primary.backgroundColor], ["rgb(255, 255, 255)", "rgb(138, 67, 18)"]);
  equal("same padding", [plain.paddingLeft, primary.paddingLeft], ["16px", "16px"]);
});

check("broken_selector.html", 800, (page, win, equal) => {
  equal("rule matches nothing", color(page, win, ".price"), "rgb(0, 0, 0)");
});

check("broken_semicolon.html", 800, (page, win, equal) => {
  const price = win.getComputedStyle(page.querySelector(".price"));
  equal("both declarations are lost", [price.color, price.fontWeight], ["rgb(0, 0, 0)", "400"]);
});
