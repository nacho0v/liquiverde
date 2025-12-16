from django.db.models import F, FloatField, ExpressionWrapper
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404


@api_view(['GET'])
def health(request):
    return Response({"status": "ok"})

@api_view(['GET'])
def products_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAdminUser])
def products_create(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def optimize_list(request):
    product_ids = request.data.get('products', [])

    if not product_ids:
        return Response(
            {"error": "products list is required"},
            status=400
        )

    products = Product.objects.filter(id__in=product_ids)

    if not products.exists():
        return Response(
            {"error": "No valid products found"},
            status=404
        )

    # Ordenar por mejor sustainability_score (mayor es mejor)
    optimized = sorted(
        products,
        key=lambda p: p.sustainability_score,
        reverse=True
    )

    serializer = ProductSerializer(optimized, many=True)
    return Response({
        "optimized_products": serializer.data
    })


@api_view(["GET"])
def product_substitutions(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Calcular score del producto original
    original_score = (
        (100 - product.carbon_footprint) +
        (100 - product.water_usage) +
        product.recyclability
    ) / 3.0

    substitutions = (
        Product.objects
        .filter(category=product.category)
        .exclude(id=product.id)
        .annotate(
            calc_score=ExpressionWrapper(
                (
                    (100 - F("carbon_footprint")) +
                    (100 - F("water_usage")) +
                    F("recyclability")
                ) / 3.0,
                output_field=FloatField()
            )
        )
        .filter(calc_score__gt=original_score)
        .order_by("-calc_score")
    )

    return Response({
        "original_product": ProductSerializer(product).data,
        "substitutions": ProductSerializer(substitutions, many=True).data
    })


