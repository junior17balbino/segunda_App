from django import forms

class CreateNewProduct(forms.Form):
    nombre = forms.CharField(label="Nombre del Producto ", max_length=100)
    precio = forms.FloatField(label="Précio del producto ")
    descripcion = forms.CharField(label="Descripción del Producto ")