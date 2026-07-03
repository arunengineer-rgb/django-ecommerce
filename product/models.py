from django.db import models
from PIL import Image

def product_image_path(instance, filename):

    create_path=f"products_image/seller_{instance.seller_id_id}/{filename}"
    return create_path

def shop_logo_path(instance,filename):
    create_path=f'shop_logo/seller_{instance.shop_owner_id}/{filename}'
    return create_path


class AddProduct(models.Model):
    product_name=models.CharField(max_length=40)
    description=models.CharField()
    price=models.IntegerField()
    item_stock=models.IntegerField()
    category=models.CharField()
    upload_image=models.ImageField(upload_to=product_image_path)
    seller_id=models.ForeignKey('user.CreateAccount',on_delete=models.CASCADE)

    def save(self):
        try:
            old = AddProduct.objects.get(id=self.id)
            if old.upload_image!=self.upload_image:
                old.upload_image.delete(save=False)
        
        except AddProduct.DoesNotExist:
            pass
         
        super().save()
        if self.upload_image:
            #import os
            #before = os.path.getsize(self.upload_image.path)
            #print(f"BEFORE: {before / 1024:.2f} KB")
            img=Image.open(self.upload_image.path)
            img.save(self.upload_image.path, quality=40, optimize=True)



class Shop(models.Model):
    shop_logo=models.ImageField(upload_to=shop_logo_path,default='default_logo/default_logo.jpg')
    shop_owner=models.ForeignKey('user.CreateAccount',on_delete=models.CASCADE)
