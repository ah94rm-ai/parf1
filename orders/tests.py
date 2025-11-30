from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from django.contrib.auth.models import Group
from rest_framework import status
from .models import Order
from catalog.models import Product, Category, Store
from users.models import SellerProfile
from .serializers import OrderSerializer

User = get_user_model()

class OrderTestCase(TestCase):
    def setUp(self):
        # Create groups
        self.seller_group = Group.objects.create(name='Seller')
        self.confirmer_group = Group.objects.create(name='Confirmer')
        self.shipping_group = Group.objects.create(name='Shipping/Logistics')
        self.accounting_group = Group.objects.create(name='Accounting')

        # Create users
        self.seller_user = User.objects.create_user('seller', 'seller@test.com', 'password')
        self.seller_user.groups.add(self.seller_group)
        self.confirmer_user = User.objects.create_user('confirmer', 'confirmer@test.com', 'password')
        self.confirmer_user.groups.add(self.confirmer_group)
        self.shipping_user = User.objects.create_user('shipping', 'shipping@test.com', 'password')
        self.shipping_user.groups.add(self.shipping_group)
        self.accounting_user = User.objects.create_user('accounting', 'accounting@test.com', 'password')
        self.accounting_user.groups.add(self.accounting_group)

        self.seller_profile = SellerProfile.objects.create(user=self.seller_user)
        self.category = Category.objects.create(name='Test Category', slug='test-category')
        self.store = Store.objects.create(name='Test Store')
        self.product = Product.objects.create(
            title='Test Product',
            sku='TP01',
            base_price=100.00,
            confirmation_fee=10.00,
            default_shipping_fee=20.00,
            category=self.category,
            store=self.store
        )

    def test_order_properties(self):
        order = Order(
            seller=self.seller_profile,
            product=self.product,
            base_price=self.product.base_price,
            confirmation_fee=self.product.confirmation_fee,
            shipping_fee=self.product.default_shipping_fee,
            seller_price=150.00
        )
        self.assertEqual(order.min_total, 130.00)
        self.assertEqual(order.platform_take, 130.00)
        self.assertEqual(order.seller_profit, 20.00)

    def test_order_serializer_valid(self):
        data = {
            'product': self.product.id,
            'quantity': 1,
            'customer_name': 'Test Customer',
            'customer_phone': '1234567890',
            'customer_address': '123 Test St',
            'city': 'Test City',
            'seller_price': 150.00
        }
        serializer = OrderSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_order_serializer_invalid_price(self):
        data = {
            'product': self.product.id,
            'quantity': 1,
            'customer_name': 'Test Customer',
            'customer_phone': '1234567890',
            'customer_address': '123 Test St',
            'city': 'Test City',
            'seller_price': 120.00 # Below the minimum of 130
        }
        serializer = OrderSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('seller_price', serializer.errors)

    def test_full_order_lifecycle(self):
        self.client = APIClient()

        # 1. Seller creates an order
        self.client.login(username='seller', password='password')
        data = {
            'product': self.product.id,
            'quantity': 1,
            'customer_name': 'Lifecycle Customer',
            'customer_phone': '9876543210',
            'customer_address': '456 Lifecycle Ln',
            'city': 'Lifecycle City',
            'seller_price': 200.00
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        order_id = response.data['id']
        self.assertEqual(Order.objects.get(id=order_id).status, 'pending_confirmation')

        # 2. Confirmer confirms the order
        self.client.login(username='confirmer', password='password')
        response = self.client.patch(f'/api/orders/{order_id}/confirm/', {'status': 'confirmed'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Order.objects.get(id=order_id).status, 'confirmed')

        # 3. Shipping team ships the order
        self.client.login(username='shipping', password='password')
        response = self.client.patch(f'/api/orders/{order_id}/ship/', {'tracking_number': '123TRACK'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Order.objects.get(id=order_id).status, 'shipped')

        # 4. Shipping team delivers the order
        response = self.client.patch(f'/api/orders/{order_id}/deliver/', {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Order.objects.get(id=order_id).status, 'delivered')
