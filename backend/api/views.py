from django.shortcuts import render
from .models import Task
from .serializers import TaskSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
# Create your views here.


# @api_view(['GET','POST'])
# def task_view(request):
#     if request.method=="GET":
#         task=Task.objects.all()
#         serializer=TaskSerializer(task,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     elif request.method=='POST':
#         serializer=TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
class TaskManager(generics.ListCreateAPIView):
    queryset=Task.objects.all()
    serializer_class=TaskSerializer
class SingleTask(generics.RetrieveUpdateDestroyAPIView):
    queryset=Task.objects.all()
    serializer_class=TaskSerializer
    lookup_field='pk'