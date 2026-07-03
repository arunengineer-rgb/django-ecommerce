from django.db import models

class CartItem(models.Model):
    customer_id=models.ForeignKey('user.CreateAccount',on_delete=models.CASCADE)
    product=models.ForeignKey('product.AddProduct',on_delete=models.CASCADE)
    qty=models.PositiveIntegerField()

    class Meta:
        unique_together = ('customer_id', 'product')
    
class Ordered(models.Model):
    STATUS_CHOICES=[
        ('Placed', 'Placed'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
        ]
    customer_id=models.ForeignKey('user.CreateAccount',on_delete=models.CASCADE)
    price=models.PositiveIntegerField()
    order_id=models.CharField(unique=True)
    qty=models.PositiveIntegerField()
    product_name=models.CharField()
    dateandtime=models.DateTimeField(auto_now_add=True)
    status=models.CharField(choices=STATUS_CHOICES,default='Placed')


