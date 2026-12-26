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
      <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.5">
        <rect x="1.5" y="2.5" width="13" height="11" rx="2" />
        <path d="M6 2.5v11" />
      </svg>
    </button>
  );
}
