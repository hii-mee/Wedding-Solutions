
from django.http import HttpResponse, JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import JSONParser

import io 

from ..models import *
from .serializers import *

class ListView(APIView):

    def get(self, *args, **kwargs):

        type = self.kwargs['type']
        if type == 'schedule':
            obj = Schedule.objects.all()
            serialized_obj = ScheduleSerializer(obj, many=True).data
        elif type == 'hall':
            obj = TheaterHall.objects.all()
            serialized_obj = TheaterHallSerializer(obj, many=True).data
        elif type == 'core':
            obj = Theater.objects.all()
            serialized_obj = TheaterSerializer(obj, many=True).data
        elif type == 'cast':
            obj = CastMember.objects.all()
            serialized_obj = CastMemberSerializer(obj, many=True).data
        
        return Response(data={'obj':serialized_obj})
        

    def post(self, *args, **kwargs):
        
        type = self.kwargs['type']
        data =  JSONParser().parse(self.request)
        if type == 'schedule':
            serializer = ScheduleSerializer(data=self.request.data)
        elif type == 'hall':
            serializer = TheaterHallSerializer(data=self.request.data)
        elif type == 'cast':
            serializer = CastMemberSerializer(data=self.request.data)
        elif type == 'core':
            serializer = TheaterSerializer(data=self.request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)
    

