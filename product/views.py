from django.contrib.postgres.search import TrigramSimilarity
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.pagination import PageNumberPagination
from .serializers import ProductCreateSerializer, ProductListSerializer
from rest_framework.permissions import BasePermission
from .models import Product
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status

class ProductPegination(PageNumberPagination):
    page_size = 2
    page_size_query_param = 'page_size'
    max_page_size = 10

class IsOwner(BasePermission):
    def hes_object_permission(self, request, view, obj):
        return obj.owner == request.user

class ProductAPIViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer

    def get_queryset(self):
        search_queryset = self.request.query_params.get('search', None)
        price_min = self.request.query_params.get('price_min', None)
        price_max = self.request.query_params.get('price_max', None)

        queryset = Product.objects.all()

        if search_queryset:
            queryset = queryset.annotate(
                similarity=TrigramSimilarity('title', search_queryset),
            ).filter(similarity__gt=0.1).order_by('-similarity')

        if price_min:
            queryset = queryset.filter(price__gte=price_min)
        if price_max:
            queryset = queryset.filter(price__lte=price_max)

        return queryset
    
    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return ProductCreateSerializer
        return ProductListSerializer
    
    def get_permissions(self):
        if self.action in ["list", "retrieve"]:

            permission_classes = [AllowAny()]
        elif self.action == "create":
            permission_classes = [IsAuthenticated()]
        else:
            permission_classes = [IsAuthenticated(),IsOwner()]

    def perform_create(self, serializer):
        serializer.save()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        return Response(
            {
                "product": serializer.data,
                "message": "Mahsulot muvaffaqiyatli yaratildi"
            },
            status=status.HTTP_201_CREATED,
        )