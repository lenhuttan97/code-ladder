from django.db.models import Avg, ProtectedError, QuerySet
from rest_framework import filters, mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from shop.models import Category, Product
from shop.serializers import (
    CategorySerializer, ProductDetailSerializer, ProductListSerializer, ReviewSerializer,
)


class ProductViewSet(viewsets.ModelViewSet):
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "category__name"]
    ordering_fields = ["price", "name"]
    ordering = ["id"]

    def get_queryset(self) -> QuerySet[Product]:
        products = Product.objects.select_related("category").annotate(average_stars=Avg("reviews__stars"))
        return products.prefetch_related("reviews") if self.action == "retrieve" else products

    def get_serializer_class(self):
        return ProductDetailSerializer if self.action == "retrieve" else ProductListSerializer

    @action(detail=True, methods=["post"], serializer_class=ReviewSerializer)
    def review(self, request: Request, pk: str) -> Response:
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(product=self.get_object())
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False)
    def cheapest(self, request: Request) -> Response:
        products = self.get_queryset().order_by("price", "id")[:3]
        return Response(ProductListSerializer(products, many=True).data)


class CategoryViewSet(mixins.ListModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = Category.objects.order_by("name")
    serializer_class = CategorySerializer

    def destroy(self, request: Request, *args: object, **kwargs: object) -> Response:
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detail": "nhóm còn sản phẩm"}, status=status.HTTP_409_CONFLICT)
