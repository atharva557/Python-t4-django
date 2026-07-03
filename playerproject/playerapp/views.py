from django.shortcuts import render,get_object_or_404,redirect

# Create your views here.
from .models import Player

def welcome(req):
    return render(req,'welcome.html')
def home(req):
    st=req.GET.get('search')
    if st:
        p=Player.objects.filter(name__icontains=st)
    else:
        p=Player.objects.all()
    return render(req,'home.html',{'players':p})
def add(req):
    if req.method == 'GET':
        return render(req, 'add_player.html')
    
    elif req.method == 'POST':
        try:
            newp = Player()
            
            newp.name = req.POST.get('name')
            newp.runs = req.POST.get('runs')
            newp.test_innings = req.POST.get('innings')
            
            newp.save()
            
            return redirect('/') 
            
        except Exception as e:
            return render(req, 'add_player.html', {'error': e})
def edit(req,pid):
    edit=get_object_or_404(Player,pk=pid)
    if req.method=='POST':
        try:
                edit.runs=req.POST.get('runs')
                edit.test_innings=req.POST.get('innings')
                edit.name=req.POST.get('name')
                edit.save()
                return redirect('/')
        except Exception as e:
                return render(req, 'add_player.html', {'error': e})
    else:
        return render(req,"edit_player.html",{'player':edit})
def delete(req,pid):
     d=get_object_or_404(Player,pk=pid)
     d.delete()
     return redirect('/')