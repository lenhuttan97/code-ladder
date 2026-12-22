from cluster import Cluster, names

cluster = Cluster()
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.write("INSERT INTO profiles VALUES (?, ?)", (2, "Minh"))
print("primary:", names(cluster.primary))
print("replica:", names(cluster.replicas[0]), "| lag:", cluster.lag(0))
cluster.catch_up(0)
print("replica:", names(cluster.replicas[0]), "| lag:", cluster.lag(0))
