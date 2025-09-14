from django.test import TestCase
from product.serializers import ProductCreateSerializer, ProductListSerializer
from  django.contrib.auth.models import User
from product.models import Product  
from django.contrib.auth import get_user_model

Uaer = get_user_model()



class ProductSerializerTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')

    
    def test_product_create_serializer_valid(self):
        deta = {
            "title": "Test Product",
            "price": "99.99",
            "descriptions": "This is a test product."
        }
        serializer = ProductCreateSerializer(
            data=deta, 
            context={"request": type("obj", (), {"user": self.user, "is_authenticated": True})()}

        )
        self.assertTrue(serializer.is_valid())
        product = serializer.save()
        self.assertEqual(product.title, deta["title"])
        self.assertEqual(product.price, float(deta["price"]))
        self.assertEqual(product.descriptions, deta["descriptions"])
    
    def test_product_list_serializer_output(self):
        product = Product.objects.create(
            owner=self.user,
            title="Test Product",
            price=99.99,
            descriptions="This is a test product."

        )
        serializer = ProductListSerializer(product)
        data = serializer.data
        self.assertEqual(data["id"], product.id)
        self.assertEqual(data["title"], product.title)
        self.assertEqual(data["price"], str(product.price))
        