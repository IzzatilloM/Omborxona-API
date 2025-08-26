from rest_framework import serializers
from .models import IncomeProduct, Sale
from main.models import Customer

class IncomeProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncomeProduct
        fields = "__all__"


class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = "__all__"

    def validate(self, data):
        customer = data.get("customer")
        if customer.debt > 500000:   # 500 ming so‘mdan katta bo‘lsa
            raise serializers.ValidationError("Mahsulot olib ketishingiz mumkin emas")
        return data
