"""Save a new name, then load the profile page from a replica."""
from cluster import Cluster, names

cluster = Cluster()
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.catch_up(0)

cluster.write("UPDATE profiles SET name = ? WHERE id = ?", ("Lan Anh", 1))
print("page shows:", names(cluster.replicas[0])[0])
