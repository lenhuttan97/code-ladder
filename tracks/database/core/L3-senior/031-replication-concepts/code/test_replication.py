import unittest

from cluster import Cluster, names
from we_do_routing import choose_server
from you_do import lost_writes, pick_new_primary, usable_replicas


class ReplicationTest(unittest.TestCase):
    def test_sync_replica_has_no_lag(self):
        cluster = Cluster(replica_count=2, synchronous=True)
        cluster.write("INSERT INTO profiles VALUES (1, 'Lan')")
        self.assertEqual([cluster.lag(0), cluster.lag(1)], [0, 0])
        self.assertEqual(names(cluster.replicas[1]), ["Lan"])

    def test_catch_up_twice_applies_once(self):
        cluster = Cluster()
        cluster.write("INSERT INTO profiles VALUES (1, 'Lan')")
        cluster.catch_up(0)
        cluster.catch_up(0)
        self.assertEqual(names(cluster.replicas[0]), ["Lan"])

    def test_routing_never_returns_stale_own_write(self):
        cluster = Cluster()
        position = cluster.write("INSERT INTO profiles VALUES (1, 'Lan')")
        self.assertEqual(choose_server(cluster, position)[0], "primary")
        cluster.catch_up(0)
        self.assertEqual(choose_server(cluster, position)[0], "replica 0")

    def test_exercises(self):
        self.assertEqual(pick_new_primary([7, 9, 8]), 1)
        self.assertEqual(lost_writes(10, [7, 9, 8]), 1)
        self.assertEqual(usable_replicas([7, 9, 10], 10, 1), [1, 2])


if __name__ == "__main__":
    unittest.main()
