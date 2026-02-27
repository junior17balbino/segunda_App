from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('productos/', views.productos, name="productos"),
    path('nuevo_producto/', views.create_product, name="nuevo_producto"),
    path('eliminar_producto/<int:id>', views.eliminar_producto, name="eliminar_producto"),
    path('crear_producto/', views.crear_producto, name="crear_producto"),
    path('editar_producto/<int:id>', views.edit, name="editar_producto"),
    path('actualizar/', views.actualizar, name="actualizar"),
]