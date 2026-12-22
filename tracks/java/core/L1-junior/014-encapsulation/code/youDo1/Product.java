public class Product {
    private final String name;
    private int price;

    public Product(String name, int price) {
        this.name = name;
        this.price = price;
    }

    public boolean changePrice(int newPrice) {
        if (newPrice <= 0) {
            return false;
        }
        price = newPrice;
        return true;
    }

    public String getName() {
        return name;
    }

    public int getPrice() {
        return price;
    }
}
