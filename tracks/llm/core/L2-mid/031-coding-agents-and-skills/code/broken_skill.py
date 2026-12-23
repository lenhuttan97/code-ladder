import sys

from validate_skill import frontmatter

sys.tracebacklimit = 0
frontmatter("\n---\nname: fix-bug\ndescription: Fix bugs.\n---\n")  # a blank line comes first
