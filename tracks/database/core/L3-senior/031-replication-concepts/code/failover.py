"""The primary dies right after a commit. What does the promoted replica hold?"""
from cluster import Cluster, names


def crash_after_commit(synchronous):
    cluster = Cluster(synchronous=synchronous)
    cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
    cluster.catch_up(0)
    cluster.write("INSERT INTO profiles VALUES (?, ?)", (2, "Minh"))
    cluster.primary.close()
    return names(cluster.replicas[0])


print("asynchronous:", crash_after_commit(synchronous=False))
print("synchronous :", crash_after_commit(synchronous=True))
