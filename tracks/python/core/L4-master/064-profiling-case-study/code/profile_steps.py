import cProfile
import pstats
import sys

import slow_log
import steps
from log_data import make_lines

function = {"slow": slow_log.summarize, "set": steps.with_user_set, "one_pass": steps.with_one_pass}[sys.argv[1]]
lines = make_lines(10_000)
with cProfile.Profile() as profile:
    function(lines)
pstats.Stats(profile).sort_stats("tottime").print_stats(5)
