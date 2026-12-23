/* Seek-safe transition helpers for the HyperFrames kit.
   Every tween uses gsap.fromTo so seeking backward restores the start state.
   Targets must be inner elements, never a .clip element itself. */

(function (window) {
  function seconds(value) {
    var n = Number(value);
    return Number.isFinite(n) ? n : 0;
  }

  // Outgoing blurs and fades out; incoming arrives blurred and sharpens.
  function fadeThrough(tl, outSel, inSel, at) {
    var t = seconds(at);
    tl.fromTo(
      outSel,
      { opacity: 1, filter: "blur(0px)" },
      { opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" },
      t,
    );
    tl.fromTo(
      inSel,
      { opacity: 0, filter: "blur(8px)" },
      { opacity: 1, filter: "blur(0px)", duration: 0.18, ease: "power2.out" },
      t + 0.12,
    );
    return tl;
  }

  // dir is the edge the element enters from: left, right, top/up, bottom/down.
  function slideIn(tl, sel, at, dir) {
    var t = seconds(at);
    var offsets = {
      left: { x: -96, y: 0 },
      right: { x: 96, y: 0 },
      top: { x: 0, y: -96 },
      up: { x: 0, y: -96 },
      bottom: { x: 0, y: 96 },
      down: { x: 0, y: 96 },
    };
    var offset = offsets[String(dir || "left").toLowerCase()] || offsets.left;
    tl.fromTo(
      sel,
      { opacity: 0, x: offset.x, y: offset.y },
      { opacity: 1, x: 0, y: 0, duration: 0.45, ease: "power3.out" },
      t,
    );
    return tl;
  }

  // Horizontal whip: outgoing leaves left blurred, incoming arrives from right.
  function whipPanCut(tl, outSel, inSel, at) {
    var t = seconds(at);
    var distance = 180;
    tl.fromTo(
      outSel,
      { opacity: 1, x: 0, filter: "blur(0px)" },
      { opacity: 0, x: -distance, filter: "blur(12px)", duration: 0.18, ease: "power2.in" },
      t,
    );
    tl.fromTo(
      inSel,
      { opacity: 0, x: distance, filter: "blur(12px)" },
      { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.18, ease: "power2.out" },
      t,
    );
    return tl;
  }

  window.fadeThrough = fadeThrough;
  window.slideIn = slideIn;
  window.whipPanCut = whipPanCut;
  window.HFTransitions = {
    fadeThrough: fadeThrough,
    slideIn: slideIn,
    whipPanCut: whipPanCut,
  };
})(window);
