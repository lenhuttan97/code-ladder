module shop.pricing {
    exports shop.pricing;
    provides shop.pricing.Discount with shop.pricing.internal.Christmas;
}
