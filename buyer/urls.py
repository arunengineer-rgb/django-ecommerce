from django.urls import path
from buyer.views import HomePageView,OrderPageView,CartPageView,CategoryPageView
from buyer.views import ProductDetailView,CartDataView,DeleteCartView,CheckOutView,LogoutView


urlpatterns=[
    path('home',HomePageView.as_view(),name='home_link'),
    path('my_orders',OrderPageView.as_view(),name='my_orders_link'),
    path('cart',CartPageView.as_view(),name='cart_link'),
    path('categories/<slug:categories>/',CategoryPageView.as_view(),name='category_link'),
    path('categories/<slug:categories>/<int:id>/',ProductDetailView.as_view(),name='product_detail_link'),
    path('cart-data/',CartDataView.as_view(),name='total_cost_link'),
    path('cart/<int:id>',DeleteCartView.as_view(),name='delete_link'),
    path('ordered/',CheckOutView.as_view(),name='success_link'),
    path('logout/', LogoutView.as_view(), name='logout_link'),


]