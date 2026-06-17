from django.shortcuts import render,redirect
from .models import Todo

def todo(request):
    item=Todo.objects.all()
    if request.method=='POST':
          a=request.POST.get('task')
          b=request.POST.get('date')
          Todo.objects.create(
            task=a,
            date=b
          )
          return redirect('todo')
    return render(request,'index.html',{'item':item})
def delete_task(request,id):
  a=Todo.objects.filter(id=id)
  a.delete()
  return redirect('todo')

def update_task(request,id):
  a=Todo.objects.get(id=id)
  if request.method=='POST':
    a.task=request.POST.get('task')
    a.date=request.POST.get('date')
    a.save()
    return redirect('todo')
  return render(request,'update.html',{'a':a})
