import unittest

import partitions
from shards import ShardedOrders, sample, shard_of
from we_do_resharding import moved_with_buckets, moved_with_modulo
from you_do import average_total, new_id


class PartitionTest(unittest.TestCase):
    def test_range_reads_only_needed_tables(self):
        conn = partitions.create()
        partitions.insert(conn, 1, "2026-01-31", 5)
        partitions.insert(conn, 2, "2026-02-01", 7)
        self.assertEqual(partitions.total_between(conn, "2026-02-01", "2026-02-28"), (7, 1))
        self.assertEqual(partitions.total_between(conn, "2026-01-31", "2026-02-01"), (12, 2))

    def test_unknown_month(self):
        with self.assertRaises(ValueError):
            partitions.partition_of("2027-01-01")


class ShardTest(unittest.TestCase):
    def test_no_row_is_lost(self):
        store = sample()
        self.assertEqual(sum(len(store.of_customer(c)) for c in range(1, 201)), 1000)

    def test_answers_match_one_database(self):
        one, four = sample(1), sample(4)
        self.assertEqual(four.biggest(10), one.biggest(10))
        self.assertAlmostEqual(average_total(four), average_total(one))

    def test_average_without_orders(self):
        self.assertIsNone(average_total(ShardedOrders(2)))

    def test_buckets_move_fewer_customers(self):
        self.assertLess(moved_with_buckets(), moved_with_modulo() / 3)

    def test_ids_do_not_collide(self):
        ids = {new_id(shard, n, 4) for shard in range(4) for n in range(100)}
        self.assertEqual(len(ids), 400)


if __name__ == "__main__":
    unittest.main()
