from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('dashboard/', views.dashboard, name='admin_dashboard'),
    path('profile/', views.admin_profile, name='admin_profile'),
    path('profile/edit/', views.edit_admin_profile, name='edit_admin_profile'),
    path('change-password/', views.admin_change_password, name='admin_change_password'),
    
    # Product management
    path('products/', views.manage_products, name='manage_products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product'),
    
    # Category management
    path('categories/', views.manage_categories, name='manage_categories'),
    path('categories/add/', views.add_category, name='add_category'),
    path('categories/edit/<int:category_id>/', views.edit_category, name='edit_category'),
    path('categories/delete/<int:category_id>/', views.delete_category, name='delete_category'),
    
    # Order management
    path('orders/', views.manage_orders, name='manage_orders'),
    path('orders/<str:order_number>/', views.admin_order_detail, name='admin_order_detail'),
    path('orders/<str:order_number>/update-status/', views.update_order_status, name='update_order_status'),
    
    # User management
    path('users/', views.manage_users, name='manage_users'),
    path('users/<int:user_id>/', views.user_detail, name='admin_user_detail'),
    path('users/<int:user_id>/toggle-status/', views.toggle_user_status, name='toggle_user_status'),
    
    # Messages
    path('messages/', views.manage_messages, name='manage_messages'),
    path('messages/<int:message_id>/', views.view_message, name='view_message'),
    path('messages/<int:message_id>/delete/', views.delete_message, name='delete_message'),
]
