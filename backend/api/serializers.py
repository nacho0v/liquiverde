from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    sustainability_score = serializers.FloatField(read_only=True)
    
    class Meta:
        model = Product
        fields = '__all__'

    def validate(self, data):
        for field in ["carbon_footprint", "water_usage", "recyclability"]:
            if not 0 <= data[field] <= 100:
                raise serializers.ValidationError(
                    f"{field} must be between 0 and 100"
                )
        return data
