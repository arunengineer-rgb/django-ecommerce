from django.http import HttpResponse
from django.views import View
from django.shortcuts import render,redirect
from .models import CreateAccount
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password
from product.models import Shop

def login_required_for_seller(func):
    def thischecker(self,request,*args,**kwargs):
        if 'user_id' in request.session and request.session.get('account_type')=='seller':
            return func(self,request,*args,**kwargs)
        return redirect('account:login_link')
    return thischecker


def login_required_for_customer(func):
    def thischecker(self,request,*args,**kwargs):
        if 'user_id' in request.session and request.session.get('account_type')=='customer':
            return func(self,request,*args,**kwargs)
        return redirect('account:login_link')
    return thischecker

class CreateAccountView(View):
    def get(self,request):
        return render(request,'create_account/create_account.html')


    def post(self,request):
        if request.POST['user_name'] and len(str(request.POST['email']))>10 and request.POST['password'] and request.POST['confirm_password'] and request.POST['email'][len(str(request.POST['email']))-10:]=='@gmail.com':
            if not CreateAccount.objects.filter(email=request.POST['email']).exists():
                if request.POST['password']==request.POST['confirm_password']:
                    new_user=CreateAccount(store_name=request.POST.get('store_name'),user_name=request.POST['user_name'],email=request.POST['email'],password=make_password(request.POST['password']),account_type=request.POST['account_type'])
                    new_user.save()
                    if request.POST['account_type']=='seller':
                        default_logo=Shop(shop_owner=CreateAccount.objects.filter(email=request.POST['email']).first())
                        default_logo.save()
                    return redirect('account:login_link')
                else:
                    messages.error(request,'Password Not Match')
                    return redirect('account:create_account_link')

            else:
                messages.error(request,'Already Exists Account')
                return redirect('account:create_account_link')
        else:
            messages.error(request,"Invalid email! Pls use Validate email")
            return redirect('account:create_account_link')
        return redirect('account:create_account_link')


class SignInView(View):
    def get(self,request):
        return render(request,'user_login/user_login.html')


    def post(self,request):
        if request.POST:
            if CreateAccount.objects.filter(email=request.POST['email']).exists():
                current_user=CreateAccount.objects.filter(email=request.POST['email']).first()
                if current_user is not None and check_password(request.POST['password'],current_user.password):
                    request.session['user_id']=current_user.id
                    request.session['account_type']=current_user.account_type
                    request.session['store_name']=current_user.store_name
                    if current_user.account_type=='seller':
                        return redirect('seller:dashboard_link')
                    else:
                        return redirect('home_link')
                else:
                    messages.error(request,"Wrong Password")
                    return redirect('account:login_link')
            else:
                messages.error(request,"Don't have Account pls Create it")
                return redirect('account:login_link')
            