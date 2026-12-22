public class Segregation {
    interface Machine {
        void print(String text);
        void scan();
    }

    static class OldPrinter implements Machine {
        public void print(String text) { System.out.println("print " + text); }
        public void scan() { throw new UnsupportedOperationException("no scanner"); }
    }

    interface Printer { void print(String text); }
    interface Scanner { String scan(); }

    static class Copier implements Printer, Scanner {
        public void print(String text) { System.out.println("print " + text); }
        public String scan() { return "page"; }
    }

    static void copy(Scanner from, Printer to) {
        to.print(from.scan());
    }

    public static void main(String[] args) {
        try {
            Machine machine = new OldPrinter();
            machine.scan();
        } catch (UnsupportedOperationException error) {
            System.out.println("compiles, then fails: " + error.getMessage());
        }
        Copier copier = new Copier();
        copy(copier, copier);
    }
}
