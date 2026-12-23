const columns = (win, element) => win.getComputedStyle(element).gridTemplateColumns.split(" ").length;
const overflows = (page) => page.documentElement.scrollWidth > page.documentElement.clientWidth;

for (const [width, expected] of [[360, 1], [599, 1], [600, 2], [899, 2], [900, 4]]) {
  check("demo.html", width, (page, win, equal) => {
    equal("columns", columns(win, page.querySelector(".cards")), expected);
    equal("no sideways scroll", overflows(page), false);
    const [name, nav] = [...page.querySelector(".top").children].map((el) => el.getBoundingClientRect());
    equal("nav sits at the right edge", [name.left, nav.right], [16, width - 16]);
  });
}

for (const [width, expected] of [[699, 1], [700, 2]]) {
  check("we_do.html", width, (page, win, equal) => {
    equal("columns", columns(win, page.querySelector(".page")), expected);
  });
}
check("we_do.html", 1000, (page, win, equal) => {
  equal("widths", [...page.querySelectorAll("main, aside")].map((el) => el.offsetWidth), [780, 200]);
});

for (const [width, expected] of [[340, 2], [640, 4], [800, 5]]) {
  check("you_do.html", width, (page, win, equal) => {
    equal("columns", columns(win, page.querySelector(".photos")), expected);
  });
}

check("broken_flex_on_child.html", 800, (page, win, equal) => {
  const [a, b] = [...page.querySelectorAll(".item")].map((el) => el.getBoundingClientRect());
  equal("items still stack", b.top >= a.bottom, true);
});

check("broken_fixed_width.html", 360, (page, win, equal) => {
  equal("page scrolls sideways", [page.documentElement.clientWidth, page.documentElement.scrollWidth], [360, 900]);
});

check("broken_media_order.html", 800, (page, win, equal) => {
  equal("media rule loses", columns(win, page.querySelector(".cards")), 1);
});
