// The project requirements that a program can check. Works for any index.html.
const inputs = (page) => [...page.querySelectorAll("input, textarea, select")];
const scrollsSideways = (page) => page.documentElement.scrollWidth > page.documentElement.clientWidth;

check("index.html", 360, (page, win, equal) => {
  equal("lang is set", page.documentElement.lang !== "", true);
  equal("viewport meta", page.querySelector('meta[name="viewport"]') !== null, true);
  equal("exactly one h1", page.querySelectorAll("h1").length, 1);
  equal("has a main", page.querySelectorAll("main").length, 1);
  equal("every image has alt and loads", [...page.images].every((img) => img.hasAttribute("alt") && img.naturalWidth > 0), true);
  equal("has a form", page.querySelector("form") !== null, true);
  equal("every field has a label", inputs(page).every((field) => field.labels.length > 0), true);
  equal("every field has a name", inputs(page).every((field) => field.name !== ""), true);
  equal("phone: no sideways scroll", scrollsSideways(page), false);
});

check("index.html", 1100, (page, win, equal) => {
  equal("desktop: no sideways scroll", scrollsSideways(page), false);
  const grids = [...page.querySelectorAll("*")].map((el) => win.getComputedStyle(el));
  const sideBySide = grids.some((s) => (s.display === "grid" && s.gridTemplateColumns.split(" ").length > 1));
  equal("desktop: some grid has two or more columns", sideBySide, true);
});
