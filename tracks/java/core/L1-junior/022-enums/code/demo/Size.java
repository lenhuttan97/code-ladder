public enum Size {
    SMALL("nhỏ", 0),
    MEDIUM("vừa", 5_000),
    LARGE("lớn", 10_000);

    private final String label;
    private final int extraPrice;

    Size(String label, int extraPrice) {
        this.label = label;
        this.extraPrice = extraPrice;
    }

    public String getLabel() {
        return label;
    }

    public int priceFrom(int basePrice) {
        return basePrice + extraPrice;
    }
}
