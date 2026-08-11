# from django.db import models



# class Order(models.Model):
#     Name=models.CharField(max_length=150,null=False,blank=False)
#     Email=models.EmailField(max_length=100 ,null=False,blank=False)
#     phone = models.CharField(max_length=50)
#     Quantity=models.CharField(max_length=100,null=False,blank=False)
#     image = models.ImageField(upload_to='images/', null=True, blank=True)
   
    
#     def __str__(self):
#         return self.Name

from django.db import models

class Order(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=15)
    qty = models.IntegerField()
    address = models.TextField(blank=True, null=True)
   

    def __str__(self):
        return self.name
    
    
