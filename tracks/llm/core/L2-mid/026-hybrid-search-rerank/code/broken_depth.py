import sys

from search import hybrid, rerank

sys.tracebacklimit = 0
rerank(0, hybrid(0), "cohere")
