from django.db import models
from Guest.models import *
from Distributor.models import *

# Create your models here.
class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=30)
    complaint_content=models.CharField(max_length=30)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_reply=models.CharField(max_length=30)
    complaint_status=models.IntegerField(default=0)
    user_idfk=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
    distributor_idfk=models.ForeignKey(tbl_distributor,on_delete=models.CASCADE,null=True)

class tbl_feedback(models.Model):
    feedback_name=models.CharField(max_length=30)
    user_idfk=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
    distributor_idfk=models.ForeignKey(tbl_distributor,on_delete=models.CASCADE,null=True)

class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_amount=models.FloatField(null=True)
    booking_status=models.IntegerField(default=0)
    user_idfk=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
    deliveryboy_idfk=models.ForeignKey(tbl_deliveryboy,on_delete=models.CASCADE,null=True)

class tbl_cart(models.Model):
    cart_qty=models.IntegerField(default=1)
    product_idfk=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    cart_status=models.IntegerField(default=0)
    booking_idfk=models.ForeignKey(tbl_booking,on_delete=models.CASCADE,null=True)

class tbl_rating(models.Model):
    rating_data=models.IntegerField()
    rating_review=models.CharField(max_length=30)
    rating_datetime=models.DateTimeField(auto_now_add=True)
    user_idfk=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    product_idfk=models.ForeignKey(tbl_product,on_delete=models.CASCADE)