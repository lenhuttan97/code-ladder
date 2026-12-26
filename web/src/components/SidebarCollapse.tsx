"use client";

import { vi } from "../messages/vi";

export function SidebarCollapse() {
  function toggle() {
    const root = document.documentElement;
    const collapsed = root.dataset.sidebar !== "collapsed";
    if (collapsed) root.dataset.sidebar = "collapsed";
    else delete root.dataset.sidebar;
    try {
      localStorage.setItem("sidebar", collapsed ? "collapsed" : "open");
    } catch {
      // Storage blocked: the choice still applies until the page is closed.
    }
  }

  return (
    <button type="button" className="sidebar-collapse" aria-label={vi.collapseSidebar} title={vi.collapseSidebar} onClick={toggle}>
      <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="m11 7-5 5 5 5M18 7l-5 5 5 5" />
      </svg>
    </button>
  );
}
