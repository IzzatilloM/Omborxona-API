from rest_framework.viewsets import ModelViewSet
from .models import Branch, Product, Customer
from .serializers import BranchSerializer, ProductSerializer, CustomerSerializer
from rest_framework.permissions import  IsAuthenticated

class BranchViewSet(ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer

class ProductViewSet(ModelViewSet):
    permission_classes = IsAuthenticated
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_object(self):
        return self.request.user

class CustomerViewSet(ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
