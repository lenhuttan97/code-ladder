from django import forms
from django.http import HttpRequest, JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from orders.models import OutOfStock, Product
from orders.services import place_order


class OrderForm(forms.Form):
    quantity = forms.IntegerField(min_value=1)
    email = forms.EmailField()
    city = forms.CharField(max_length=50)


@require_POST
def buy(request: HttpRequest, product_id: int) -> JsonResponse:
    product = get_object_or_404(Product, pk=product_id)
    form = OrderForm(request.POST)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=422)
    try:
        order = place_order(product, **form.cleaned_data)
    except OutOfStock:
        return JsonResponse({"detail": "hết hàng"}, status=409)
    return JsonResponse({"id": order.pk, "total": order.total}, status=201)
