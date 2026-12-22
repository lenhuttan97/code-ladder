from django.db import transaction
from rest_framework import serializers

from shop.models import Category, Product, Review


class ReviewSerializer(serializers.ModelSerializer):
    stars = serializers.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Review
        fields = ["stars", "text"]


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(slug_field="name", queryset=Category.objects.all())
    reviews = ReviewSerializer(many=True, read_only=True)
    final_price = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ["id", "name", "category", "price", "sale_price", "final_price", "reviews"]
        extra_kwargs = {"price": {"min_value": 1}}

    def get_final_price(self, product: Product) -> int:
        return product.price if product.sale_price is None else product.sale_price

    def validate_name(self, value: str) -> str:
        if value.isupper():
            raise serializers.ValidationError("Đừng viết hoa cả tên.")
        return value

    def validate(self, data: dict[str, object]) -> dict[str, object]:
        price = data.get("price", getattr(self.instance, "price", None))
        sale_price = data.get("sale_price", getattr(self.instance, "sale_price", None))
        if sale_price is not None and price is not None and sale_price >= price:
            raise serializers.ValidationError({"sale_price": "Giá giảm phải thấp hơn giá gốc."})
        return data


class CategoryWithProductsSerializer(serializers.ModelSerializer):
    class NewProduct(serializers.ModelSerializer):
        class Meta:
            model = Product
            fields = ["name", "price"]

    products = NewProduct(many=True)

    class Meta:
        model = Category
        fields = ["id", "name", "products"]

    @transaction.atomic
    def create(self, validated_data: dict[str, object]) -> Category:
        products = validated_data.pop("products")
        category = Category.objects.create(**validated_data)
        Product.objects.bulk_create(Product(category=category, **product) for product in products)
        return category
