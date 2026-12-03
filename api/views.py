from rest_framework import generics, permissions, views, status
from rest_framework.response import Response
from api.models import Product
from django.db.models import Q
from django.shortcuts import get_object_or_404
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from api.serializers import TestEndpointSerializer, ProductSerializer, SingleProductSerializer
# Create your views here.
class TestEndpointView(generics.GenericAPIView):
    serializer_class = TestEndpointSerializer
    def get(self, request):
        return Response(data={"message": "OK"}, status=200)
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(data={"message":"This is a post request response"}, status=201)

class ProductView(generics.GenericAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        search_param = self.request.query_params.get("search")
        all_products = Product.objects.all().order_by('-created_at')
        if search_param:
            all_products = all_products.filter(Q(name__icontains=search_param) | Q(description__icontains=search_param))
        return all_products
    
    @swagger_auto_schema(
            manual_parameters= [
                openapi.Parameter('search', openapi.IN_QUERY, description="Search product by name",
                                  type=openapi.TYPE_STRING, required=False)
            ]
        
    )
    def get(self, request):
        products = self.get_queryset()

        page = self.paginate_queryset(products)
        if page is not None:
            serializer = self.serializer_class(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.serializer_class(products, many=True)
        return Response(data=serializer.data, status=200)
    
    def post(self, request):
        user = request.user
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(seller=user)
        return Response(data=serializer.data, status=201)

class SingleProductView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SingleProductSerializer
    def get_queryset(self):
        id = self.kwargs["id"]
        product = get_object_or_404(Product, id=id)
        return product
    
    def get(self, request, id):
        product = self.get_queryset()
        serializer = self.serializer_class(product)
        return Response(data=serializer.data, status=200)
    
    def patch(self, request, id):
        product = self.get_queryset()
        if product.seller != request.user:
            return Response(data={"message": "Unauthorized"}, status= status.HTTP_401_UNAUTHORIZED)
        serializer = self.serializer_class(instance=product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=200)
    
    def delete(self, request, id):
        product = self.get_queryset()
        if product.seller != request.user:
            return Response(data={"message": "Unauthorized"}, status= status.HTTP_401_UNAUTHORIZED)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

