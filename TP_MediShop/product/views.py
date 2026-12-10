
# 1. IMPORTATIONS

from django.shortcuts import get_object_or_404
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Product
from .serializers import ProductSerializer


# 2. READ - Lire tous les produits

@api_view(['GET'])
def get_products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)

    return Response({"products": serializer.data})


# 3. READ - Lire un seul produit

@api_view(['GET'])
def get_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    serializer = ProductSerializer(product)

    return Response({"product": serializer.data})


# 4. CREATE - Ajouter un produit

@api_view(['POST'])
def new_product(request):
    serializer = ProductSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED
    )


# 5. UPDATE - Modifier un produit

@api_view(['PUT', 'PATCH'])
def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    serializer = ProductSerializer(
        product,
        data=request.data,
        partial=(request.method == 'PATCH')
    )

    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(serializer.data)


# 6. DELETE - Supprimer un produit

@api_view(['DELETE'])
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()

    return Response(
        status=status.HTTP_204_NO_CONTENT
    )

# PAGE D'ACCUEIL MEDISHOP

def home(request):
    return render(request, "index.html")