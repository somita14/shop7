from attr.validators import min_len
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, MinValueValidator, MaxValueValidator, \
    RegexValidator
from django.db import models
from accounts.models import CustomUser


#############category###################
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField()
    is_active = models.BooleanField(default=True)


############products#######################
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.PositiveIntegerField()
    image = models.ImageField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


###############color#############
class ProductColor(models.Model):
    name = models.CharField(max_length=100)
    color_code = models.CharField(max_length=7, unique=True)


###############size#############
class ProductSize(models.Model):
    name = models.CharField(max_length=100)


##############variant###########
class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    color = models.ForeignKey(ProductColor, on_delete=models.PROTECT)
    size = models.ForeignKey(ProductSize, on_delete=models.PROTECT)
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "Product Variants"
        constraints = [
            models.UniqueConstraint(
                fields=["product", "color", "size"],
                name="unique_product_color_size",
            )
        ]


################discount#############
class Discount(models.Model):
    title = models.CharField(max_length=100)
    percentage = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)


###############review##############
class Reviews(models.Model):
    customer = models.ForeignKey(CustomUser, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    comments = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


###############banner#############
class Banners(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField()
    description = models.TextField()
    link = models.URLField()
    is_active = models.BooleanField(default=True)
