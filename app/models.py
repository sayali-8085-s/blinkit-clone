from django.db import models

# Create your models here.
class Admindata(models.Model):
    adminname=models.CharField(max_length=50)
    adminemail=models.EmailField()
    admincontact=models.IntegerField()
    admindob=models.DateField()
    admingender=models.CharField(max_length=50)
    adminpass=models.CharField(max_length=50)


# class Product(models.Model):
#     product_name=models.CharField(max_length=20)
#     product_price=models.IntegerField()
#     product_image=models.ImageField(upload_to='product_image/')

#     def __str__(self):
#         return self.product_name




# class additem(models.Model):
#     bookimage=models.ImageField(upload_to='image/')
#     bookname=models.CharField(max_length=50)
#     bookprice=models.IntegerField()



# payment gatway

# class ItemInfo(models.Model):
#     iten_name = models.CharField(max_length=200)
#     item_desc = models.CharField(max_length=200)
#     item_price = models.IntegerField()
#     # item_image = models.ImageField(upload_to="image")

# class Product(models.Model):
#     amount = models.CharField(max_length=100 , blank=True)
#     order_id = models.CharField(max_length=1000 )
#     razorpay_payment_id = models.CharField(max_length=1000 ,blank=True)
#     paid = models.BooleanField(default=False)
#     def _str_(self):
#         return self.name





class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/')
    # Is field se hum decide karenge ki item kaunsa hai
    category = models.CharField(max_length=50) 
    
    def __str__(self):
        return f"{self.name} ({self.category})"
    


class Product1(models.Model):
    amount = models.CharField(max_length=100 , blank=True)
    order_id = models.CharField(max_length=1000 )
    razorpay_payment_id = models.CharField(max_length=1000 ,blank=True)
    paid = models.BooleanField(default=False)    