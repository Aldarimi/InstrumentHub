from django.db import models
from Admin.models import *
# Create your models here.
class tbl_user(models.Model):
    user_name=models.CharField(max_length=30)
    user_email=models.CharField(max_length=30)
    user_contact=models.CharField(max_length=30)
    user_address=models.CharField(max_length=30)
    user_password=models.CharField(max_length=30)
    user_gender=models.CharField(max_length=30)
    place_idfk=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_photo=models.FileField(upload_to="Assets/User")
    user_proof=models.FileField(upload_to="Assets/User")
class tbl_distributor(models.Model):
    distributor_name=models.CharField(max_length=30)
    distributor_email=models.CharField(max_length=30)
    distributor_contact=models.CharField(max_length=30,null=True)
    distributor_password=models.CharField(max_length=30) 
    distributor_proof=models.FileField(upload_to="Assets/User")
    distributor_photo=models.FileField(upload_to="Assets/User")
    distributor_status=models.IntegerField(default=0)
    place_idfk=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
class tbl_deliveryboy(models.Model):
    deliveryboy_name=models.CharField(max_length=30)
    deliveryboy_email=models.CharField(max_length=30)
    deliveryboy_password=models.CharField(max_length=30)
    deliveryboy_contact=models.CharField(max_length=30,null=True)
    deliveryboy_proof=models.FileField(upload_to="Assets/User")
    deliveryboy_photo=models.FileField(upload_to="Assets/User")
    deliveryboy_status=models.IntegerField(default=0)
    city_idfk=models.ForeignKey(tbl_city,on_delete=models.CASCADE)



