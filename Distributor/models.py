from django.db import models
from Admin.models import *
from Guest.models import *
from Distributor.models import *
# Create your models here.
class tbl_product(models.Model):
    product_name=models.CharField(max_length=30)
    product_price=models.CharField(max_length=30)
    product_photo=models.FileField(upload_to="Assets/User")
    brand_idfk=models.ForeignKey(tbl_brand,on_delete=models.CASCADE)
    subcategory_idfk=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE)
    type_idfk=models.ForeignKey(tbl_typesize,on_delete=models.CASCADE)
    distributor_idfk=models.ForeignKey(tbl_distributor,on_delete=models.CASCADE)

class tbl_addstock(models.Model):
    stock_quantity=models.CharField(max_length=30)
    stock_date=models.DateField(auto_now_add=True)
    product_idfk=models.ForeignKey(tbl_product,on_delete=models.CASCADE)

