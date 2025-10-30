from django.test import TestCase
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_user_profile_creation(self):
        """Test that user profile is created automatically"""
        self.assertTrue(hasattr(self.user, 'profile'))
        self.assertIsInstance(self.user.profile, UserProfile)

    def test_user_profile_str(self):
        """Test the string representation"""
        self.user.profile.name = "Test User"
        expected = f"Test User ({self.user.username})"
        self.assertEqual(str(self.user.profile), expected)

    def test_age_validation(self):
        """Test age validation"""
        profile = self.user.profile
        profile.age = 25
        profile.full_clean()  # Should not raise

        profile.age = 17
        with self.assertRaises(Exception):
            profile.full_clean()