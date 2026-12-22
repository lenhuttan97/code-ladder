class Email {
    String address;

    Email(String address) {
        if (!address.contains("@")) {
            throw new IllegalArgumentException("Email không hợp lệ: " + address);
        }
        this.address = address;
    }
}
