from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
import uuid

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

STATES = [
    ("OYO", "Oyo"),
    ("OGUN", "Ogun"),
    ("ABIA", "Abia"),
    ("ANAMBRA", "Anambra"),
    ("KEBBI", "Kebbi")
]

GENDER = [
    ("MALE", "Male"),
    ("FEMALE", "Female")
]

TYPE = [
    ("BUYER", "Buyer"),
    ("SELLER", "Seller")
]

class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    email = models.EmailField(unique=True, null=False, blank=False)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    phone = models.CharField(max_length=15)
    type = models.CharField(choices=TYPE, default=TYPE[0][0])
    state_of_origin = models.CharField(max_length=15, choices=STATES, default=STATES[0][0])
    gender = models.CharField(max_length=6, choices=GENDER, default=GENDER[0][0])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return self.email