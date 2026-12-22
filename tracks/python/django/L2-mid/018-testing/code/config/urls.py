from django.urls import path

from orders import views

urlpatterns = [path("products/<int:product_id>/buy/", views.buy, name="buy")]
