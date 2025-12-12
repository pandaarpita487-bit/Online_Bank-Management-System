from django.shortcuts import render
from signup.models import signup_master
from user.models import Transaction
from django.contrib.auth import logout as auth_logout
from django.shortcuts import redirect
    

# Create your views here.
def userhome(request): 
     name=request.session.get('name') 
     account_no=request.session.get('account_no') 
     email=request.session.get("email") 
     mobile=request.session.get("mobile_no") 
     
     return render(request,'userhome.html', {'email':email,'mobile_no':mobile,'name':name,'account_no':account_no})
def deposite_withdraw(request): 
     account_no=request.session.get('account_no') 
     ob=signup_master.objects.get(account_no=account_no)  
     if request.method=="POST": 
          amount=request.POST.get('amt')
          print ( request.POST )  
          if request.POST['TransactionType'] == 'Deposit' : 
               type = 'Deposit' 
          else :  
               type = 'Withdraw' 
               
          Transaction.objects.create(
               account_no = ob , 
               amount=amount,
               type = type 
               ) 
          ob.save() 
          return render(request,'transaction.html',{'msg':f'{type} sucess'}) 
     return render(request,'transaction.html') 
def current_balance(request): 
    account_no = request.session.get('account_no') 
    ob = signup_master.objects.get(account_no=account_no) 
    obj = Transaction.objects.filter(account_no=ob)   
    total_deposit = sum(item.amount for item in obj if item.type == 'Deposit') 
    total_withdraw = sum(item.amount for item in obj if item.type == 'Withdraw') 
    current_balance=int(total_deposit-total_withdraw) 

    return render(request, 'current_balance.html', {'data': obj,'balance':current_balance, 'total_deposit': total_deposit,"total_withdraw":total_withdraw,}) 
def balance_details(request): 
     account_no=request.session.get('account_no') 
     ob=signup_master.objects.get(account_no=account_no) 
     obj=Transaction.objects.filter(account_no = ob)[::-1] 
     total_deposit = sum(item.amount for item in obj if item.type == 'Deposit') 

     return render(request,'balance_history.html', {'total_deposit':total_deposit,'data':obj,'data1':ob})


def logout_view(request):
    auth_logout(request)
    return redirect('login')