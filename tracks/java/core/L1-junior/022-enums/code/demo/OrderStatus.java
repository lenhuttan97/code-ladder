public enum OrderStatus {
    NEW, PAID, SHIPPED, CANCELLED;

    public boolean canCancel() {
        return switch (this) {
            case NEW, PAID -> true;
            case SHIPPED, CANCELLED -> false;
        };
    }
}
