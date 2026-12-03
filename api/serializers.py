from rest_framework import serializers
from api.models import Product

class TestEndpointSerializer(serializers.Serializer):
    name = serializers.CharField()
    address = serializers.CharField()


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id","name", "quantity", "price", "description"]

class SingleProductSerializer(ProductSerializer):
    seller_details = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ProductSerializer.Meta.fields + ["seller_details", "created_at"]
    def get_seller_details(self, value):
        return {
            "id": str(value.seller.id),
            "first_name": value.seller.first_name,
            "last_name": value.seller.last_name,
        }
