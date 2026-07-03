from django.db import models


class CreateAccount(models.Model):

    store_name=models.CharField(max_length=20,null=True,blank=False)
    user_name=models.CharField(max_length=20,null=False,blank=False)
    email=models.EmailField(max_length=30,null=False,unique=True,blank=False)
    password=models.CharField(max_length=10,null=False,blank=False)
    account_type=models.CharField()

