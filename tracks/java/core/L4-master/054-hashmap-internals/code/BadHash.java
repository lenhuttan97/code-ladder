public class BadHash {
    static int comparisons;

    record GoodKey(int id) {
        @Override
        public boolean equals(Object other) {
            comparisons++;
            return other instanceof GoodKey key && key.id == id;
        }

        @Override
        public int hashCode() {
            return Integer.hashCode(id);
        }
    }

    record ConstantKey(int id) {
        @Override
        public boolean equals(Object other) {
            comparisons++;
            return other instanceof ConstantKey key && key.id == id;
        }

        @Override
        public int hashCode() {
            return 42;
        }
    }

    public static void main(String[] args) {
        SimpleHashMap<GoodKey, Integer> good = new SimpleHashMap<>();
        SimpleHashMap<ConstantKey, Integer> bad = new SimpleHashMap<>();
        for (int id = 0; id < 1_000; id++) {
            good.put(new GoodKey(id), id);
            bad.put(new ConstantKey(id), id);
        }
        System.out.println("longest chain: good " + good.longestChain() + ", constant " + bad.longestChain());

        comparisons = 0;
        good.get(new GoodKey(0));
        System.out.println("comparisons, good hash: " + comparisons);
        comparisons = 0;
        bad.get(new ConstantKey(0));
        System.out.println("comparisons, constant hash: " + comparisons);
    }
}
