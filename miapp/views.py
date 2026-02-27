from django.shortcuts import render, redirect
from .models import Producto
from .forms import CreateNewProduct

# Create your views here.
def index(request):
    return render(request, "index.html")

def productos(request):
    productos = Producto.objects.all()
    return render(request, 'productos/productos.html', {
        'productos': productos
    })

def create_product(request):
    if request.method == 'GET':
        return render(request, 'productos/nuevo_producto.html', {
            'form': CreateNewProduct()
        })
    else:
        Producto.objects.create(nombre=request.POST['nombre'], precio=request.POST['precio'], descripcion=request.POST['descripcion'])
        return redirect('/productos')

def eliminar_producto(request, id):
    producto = Producto.objects.get(id=id)
    producto.delete()
    productos =  Producto.objects.all()
    return render(request, 'productos/productos.html', {
        'productos': productos})

def edit(request, id):
    producto = Producto.objects.get(id=id)
    return render(request, "productos/editar_producto.html", {"producto": producto})

def actualizar(request):
    nombre= request.POST["nombre"]
    precio= request.POST["precio"]
    descripcion= request.POST["descripcion"]

    producto = Producto.objects.get(nombre=nombre)
    producto.nombre = nombre
    producto.precio = precio
    producto.descripcion = descripcion
    producto.save()
    return redirect('/productos')

def crear_producto(request):
    if request.method == 'GET':
        return render(request, 'productos/nuevo_producto.html')
    else:
        Producto.objects.create(nombre=request.POST['nombre'], precio=request.POST['precio'], descripcion=request.POST['descripcion'])
        return redirect('/productos')

