from django.shortcuts import render , redirect, get_object_or_404
from .forms import TaskForm
from .models import Task
from .forms import RegisterForm
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required\

from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import Taskserializers




@api_view(['GET'])
def api_task_list(request):

   tasks = Task.objects.all()

   serializer = Taskserializers(tasks,many=True)
   return Response(serializer.data)


@api_view(['POST'])
def api_create_task(request):

   serialzer = Taskserializers(data=request.data)
   if serialzer.is_valid():
      serialzer.save()
      return Response(serialzer.data)
   return Response(serialzer.errors)
          





@login_required
def task_list(request):
    
    tasks = Task.objects.all()
    search = request.GET.get('search')
    priority = request.GET.get('priority')
    completed = request.GET.get('completed')
    

    if search:
       tasks = tasks.filter(title__icontains=search)

    if priority:
       tasks = tasks.filter(priority=priority)  

    if completed == 'yes':
       tasks = tasks.filter(completed=True)

    tasks = tasks.order_by('title')
        

    return render (
        request,'tasks/task_list.html',
        {'tasks':tasks}
    )

def create_task(request):
    if request.method == 'POST':
     form= TaskForm(request.POST,request.FILES)

     if form.is_valid():
        form.save()
        return redirect('task_list')
    
    else :
       form = TaskForm()
    
    return render(request,'tasks/create_task.html',{'form': form} )

def update_task(request):
   task = Task.objects.get(id=id)

   form = TaskForm(request.POST or None,instance =task)

   return render(request,'task/update_task.html',{'form':form})

def delete_task(request,task_id):
   task = Task.objects.get(id=task_id)
   task.delete()
   return redirect('task_list')

def register(request):
   
   if request.method == 'POST':
      form = RegisterForm(request.POST)

      if form.is_valid():
         form.save()
         return redirect('login')
    
   else:
      form = RegisterForm()

   return render(request,'tasks/register.html',{'form':form})

def user_login(request):
   if request.method == 'POST':
    #   print(request.POST)
      username = request.POST['username']
      password = request.POST['password']

    #   print("Username:", username)
    #   print("Password:", password)
    

      user = authenticate(request,username=username,password=password)

      if user is not None :
         login(request,user)
         return redirect('task_list')
      
   return render(request,'tasks/login.html')  




def user_logout(request) :
   logout(request)
   return redirect('login')

def dashboard(request):
   tatal_tasks = Task.objects.count()

   completed_tasks = Task.objects.filter(completed = True).count()

   pending_tasks = Task.objects.filter(completed = False).count()

   higher_priority_tasks = Task.objects.filter(priority = 'High').count()

   context = {
      'total_tasks': tatal_tasks,
      'completed_tasks': completed_tasks,
      'pending_tasks':pending_tasks,
      'higher_priority_tasks':higher_priority_tasks,
      
      }
   
   return render(request,'tasks/dashboard.html',context)


def complete_task(request,task_id):
   task = get_object_or_404(Task,id=task_id)

   task.completed=True
   task.save()

   return redirect('task_list')






   

      