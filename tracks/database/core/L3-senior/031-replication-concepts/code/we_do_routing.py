"""Read from a replica only when it already holds the user's own last write."""
from cluster import Cluster, names


def choose_server(cluster, last_write):
    for index, position in enumerate(cluster.applied):
        if position >= last_write:
            return f"replica {index}", cluster.replicas[index]
    return "primary", cluster.primary


if __name__ == "__main__":
    cluster = Cluster(replica_count=2)
    position = cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
    for step in ("replicas behind", "replica 1 caught up"):
        server, conn = choose_server(cluster, position)
        print(f"{step}: read from {server}:", names(conn))
        cluster.catch_up(1)
    print("another user, no write:", choose_server(cluster, 0)[0])
