from django.shortcuts import render
from . import webs3
webs3.call_me_first()
temp = ['Lend ID', 'Student ID', 'Department ID', 'Book ID', 'Book Name','Author','Edition','Publication','Time','Fine']
# Create your views here.
def index(request):
    return render(request, 'index.html', {})

def regstudent(request):
    if(request.method=='POST'):
        s=int(request.POST['sid'])
        d=int(request.POST['did'])
        webs3.reg_student(s,d)
    return render(request, 'regstudent.html', {})

def returnbook(request):
    if(request.method=='POST'):
        s=int(request.POST['sid'])
        l=int(request.POST['lid'])
        d=int(request.POST['did'])
        b=int(request.POST['bookid'])
        da=int(request.POST['Damage'])
        
        # g=False
        # if(da=='true'):
        #     g=True
        webs3.returnbook(l,s,d,b,da)
        
        #print(l,s,d,b,da)
    return render(request, 'return.html', {})

def lending(request):
    if(request.method=='POST'):
       s=int(request.POST['sid'])
       d=int(request.POST['did'])
       b=int(request.POST['bookid'])
       webs3.lend_book(s,d,b)
       print(s,d,b)
    return render(request, 'lend.html', {})

def book(request):
    if(request.method=='POST'):
        b=request.POST['book_name']
        au=request.POST['author']
        e=int(request.POST['edition'])
        p=request.POST['publication']
        webs3.register_new_book(au,e,b,p)
        print(b,au,e,p)
  
    return render(request, 'book.html', {})

def search(request):
    if(request.method=='POST'):
        r=int(request.POST['returnid'])

        #r = int(request.GET['returnid'])
        print(r)
        webs3.retrive_data(1)
        re=webs3.retrive_data(r)
        cont = {
            'left':temp,
            'data':re
        }
        return render(request,'temp.html',cont)

        # context ={res}
        # print(context)
        # return context
        
    return render(request,'search.html',)

def login(request):
    if request.method == 'POST':
        uname = request.POST['uname']    
        passw = request.POST['passw']
        if uname == 'admin' and passw == 'sastra':
            return render(request,'regstudent.html')
        if uname == 'manager' and passw == 'library':
            return render(request,'book.html')  

    return render(request,'login.html',)