"""A replica copies mistakes too."""
from cluster import Cluster, names

cluster = Cluster(synchronous=True)
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.write("DELETE FROM profiles")
print("primary:", names(cluster.primary))
print("replica:", names(cluster.replicas[0]))
