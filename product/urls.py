from django.urls import path
from .views import DashBoardView,AddProductView,ProductInfoView,ProductUpdateView,Delete
from .views import ProfileSettingsView,RemoveLogo,OrderView
from .views import LogoutView


app_name='seller'

urlpatterns=[
    path('dashboard',DashBoardView.as_view(),name='dashboard_link'),
    path('dashboard/products_list',AddProductView.as_view(),name='add_product_link'),
    path('dashboard/add_product',ProductInfoView.as_view(),name='product_info_link'),
    path('dashboard/products_list/<int:id>',ProductUpdateView.as_view(),name='product_update_link'),
    path('dashboard/products_list/delete/<int:id>',Delete.as_view(),name='delete_link'),
    path('dashboard/profile_settings',ProfileSettingsView.as_view(),name='settings_link'),
    path('dashboard/profile_settings/<int:remove_id>',RemoveLogo.as_view(),name='remove_logo_link'),
    path('dashboard/orders/',OrderView.as_view(),name='orders_link'),
    path('dashboard/orders/<int:id>',OrderView.as_view(),name='order_update_link'),
    path('logout',LogoutView.as_view(),name='logout_link'),


]