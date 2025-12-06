from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=30)

class tbl_category(models.Model):
    category_name=models.CharField(max_length=30)

class tbl_subcategory(models.Model):
    subcategory_name=models.CharField(max_length=30)
    category_id=models.ForeignKey(tbl_category,on_delete=models.CASCADE)
    
class tbl_typesize(models.Model):
    typesize_name=models.CharField(max_length=30)
    subcategory_idfk=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE)


class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=30)
    type_idfk=models.ForeignKey(tbl_typesize,on_delete=models.CASCADE)




class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=30)
    admin_email=models.CharField(max_length=30)
    admin_password=models.CharField(max_length=30)

class tbl_city(models.Model):
    city_name=models.CharField(max_length=50)
    district_id=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    city_id=models.ForeignKey(tbl_city,on_delete=models.CASCADE)

