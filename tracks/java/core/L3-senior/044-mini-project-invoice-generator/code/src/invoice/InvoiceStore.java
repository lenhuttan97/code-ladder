package invoice;

interface InvoiceStore {
    int nextSequence(int year);

    void save(Invoice invoice);
}
