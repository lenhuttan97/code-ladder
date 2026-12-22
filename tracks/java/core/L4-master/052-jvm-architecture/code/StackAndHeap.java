public class StackAndHeap {
    static class Cart {
        int items;
    }

    static void change(int count, Cart cart) {
        count = 99;
        cart.items = 99;
        cart = new Cart();
        cart.items = 1;
    }

    public static void main(String[] args) {
        int count = 2;
        Cart cart = new Cart();
        cart.items = 2;
        change(count, cart);
        System.out.println("count = " + count + ", cart.items = " + cart.items);
    }
}
