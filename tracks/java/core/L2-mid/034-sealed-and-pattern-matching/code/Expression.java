public class Expression {
    sealed interface Expr {}

    record Num(int value) implements Expr {}

    record Add(Expr left, Expr right) implements Expr {}

    record Mul(Expr left, Expr right) implements Expr {}

    static int evaluate(Expr expr) {
        return switch (expr) {
            case Num(int value) -> value;
            case Add(Expr left, Expr right) -> evaluate(left) + evaluate(right);
            case Mul(Expr left, Expr right) -> evaluate(left) * evaluate(right);
        };
    }

    static String show(Expr expr) {
        return switch (expr) {
            case Num(int value) -> String.valueOf(value);
            case Add(Expr left, Num(int zero)) when zero == 0 -> show(left);
            case Add(Expr left, Expr right) -> "(" + show(left) + " + " + show(right) + ")";
            case Mul(Expr left, Expr right) -> show(left) + " * " + show(right);
        };
    }

    public static void main(String[] args) {
        Expr expr = new Mul(new Add(new Num(2), new Num(3)), new Add(new Num(4), new Num(0)));
        System.out.println(show(expr) + " = " + evaluate(expr));
    }
}
