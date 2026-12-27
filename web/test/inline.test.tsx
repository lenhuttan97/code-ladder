import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import { inlineCode } from "../src/lib/inline";

it("turns backtick spans into code and leaves the rest as text", () => {
  expect(renderToStaticMarkup(<>{inlineCode("In bằng `print` và <b>")}</>)).toBe("In bằng <code>print</code> và &lt;b&gt;");
  expect(renderToStaticMarkup(<>{inlineCode("một ` lẻ")}</>)).toBe("một ` lẻ");
});
