from django.test import TestCase
from django.contrib.auth.models import User
from decimal import Decimal
from .models import Item


class ItemModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.item = Item.objects.create(
            name='Test Item',
            type='electronics',
            price=Decimal('100.00'),
            cost=Decimal('60.00'),
            description='Test description',
            created_by=self.user
        )

    def test_item_creation(self):
        """Test item is created correctly"""
        self.assertEqual(self.item.name, 'Test Item')
        self.assertEqual(self.item.type, 'electronics')
        self.assertEqual(self.item.price, Decimal('100.00'))

    def test_profit_margin_calculation(self):
        """Test profit margin property"""
        expected_margin = 40.0  # (100 - 60) / 100 * 100
        self.assertEqual(self.item.profit_margin, expected_margin)

    def test_item_str(self):
        """Test string representation"""
        self.assertEqual(str(self.item), 'Test Item')