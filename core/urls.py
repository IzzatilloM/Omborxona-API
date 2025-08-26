from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from main.views import BranchViewSet, ProductViewSet, CustomerViewSet
from stats.views import IncomeProductViewSet, SaleViewSet
from users.views import UserViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = routers.DefaultRouter()
router.register("branches", BranchViewSet)
router.register("products", ProductViewSet)
router.register("customers", CustomerViewSet)
router.register("income-products", IncomeProductViewSet)
router.register("sales", SaleViewSet)
router.register("users", UserViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # JWT auth
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
