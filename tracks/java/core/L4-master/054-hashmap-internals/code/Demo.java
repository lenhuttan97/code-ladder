public class Demo {
    public static void main(String[] args) {
        for (String key : new String[] {"tea", "milk", "Aa", "BB"}) {
            int hash = SimpleHashMap.spread(key);
            System.out.printf("%-4s hash %8d bucket %2d of 16, %2d of 32%n", key, hash, hash & 15, hash & 31);
        }

        SimpleHashMap<Integer, String> orders = new SimpleHashMap<>();
        for (int id = 1; id <= 13; id++) {
            orders.put(id, "order " + id);
            if (id >= 12) {
                System.out.println(orders.size() + " entries, " + orders.buckets() + " buckets");
            }
        }
        System.out.println(orders.get(7) + ", " + orders.get(99));
    }
}
