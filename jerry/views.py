from django.shortcuts import render
from. import forms

def display(request):
    count=request.COOKIES.get('count',0)
    totcount=int(count)+1 # test
    request.session['count']=totcount
    print(request.session.get_expiry_date())
    return render(request,'jerry/sign.html',{'count':totcount})


# Create your views here.
#def display(request):
 #   count=request.COOKIES.get('count',0)
 #   totcount=int(count)+1
  #  end="YOU REACHED THELIMIT"
   # response=render(request,'jerry/sign.html',{'count':totcount})
    #response2=render(request,'jerry/sign.html',{'limit':end})
 #   response.set_cookie('count',totcount)
  #  if(totcount==75):
  #      return response2
  #  return response#



