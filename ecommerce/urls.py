from django.urls import path
from . import views

urlpatterns = [
    path('home', views.home, name='home'),
    path('categorias', views.categorie, name='categorias'),
    path('productos', views.productos, name='productos'),
    path('producto-unico/<int:pk>/', views.producto_unico, name='producto_unico'),  
    path('carrito', views.carrito, name='carrito'),
    path('agregar-carrito/<int:pk>/', views.agregar_carrito, name='agregar_carrito'),  
    path('eliminar-carrito/<int:pk>/', views.eliminar_carrito, name='eliminar_carrito'),  
    path('agregar-carrito-ajax/', views.agregar_carrito_ajax, name='agregar_carrito_ajax'),
    path('actualizar-carrito-ajax/', views.actualizar_carrito_ajax, name='actualizar_carrito_ajax'),
    path('confirmar-compra/', views.confirmar_compra, name='confirmar_compra'),
    path('aplicar-descuento-ajax/', views.aplicar_descuento_ajax, name='aplicar_descuento_ajax'),
    path('agregar-al-carrito/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('agregar-al-carrito-ajax/', views.agregar_al_carrito_ajax, name='agregar_al_carrito_ajax'),
    path('buscar/', views.buscar_productos, name='buscar_productos'),
]