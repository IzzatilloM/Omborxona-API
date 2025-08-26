from rest_framework.viewsets import ModelViewSet
from .models import IncomeProduct, Sale
from .serializers import IncomeProductSerializer, SaleSerializer

class IncomeProductViewSet(ModelViewSet):
    queryset = IncomeProduct.objects.all()
    serializer_class = IncomeProductSerializer

class SaleViewSet(ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
