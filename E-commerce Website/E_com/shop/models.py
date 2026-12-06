from django.db import models

# Create your models here.

class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=50)
    category = models.CharField(max_length=50, default='')
    subCategory = models.CharField(max_length=50, default='')
    Price = models.DecimalField(default=0)
    desc = models.CharField(max_length=200)
    pub_date = models.DateField( )
    image = models.ImageField(upload_to='shop/images/', default='')

    def __str__(self):
        return self.product_name


