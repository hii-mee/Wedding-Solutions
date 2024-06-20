
from rest_framework import serializers
from ..models import *

class ScheduleSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    schedule_day = serializers.ChoiceField(choices=DAY_CHOICES, required=False, read_only=True)
    schedule_time = serializers.TimeField(required=False,) 

    def create():
        return Schedule.objects.create()
    
    def update(self, instance, validated_data):
        instance.schedule_day = validated_data.get('schedule_day', instance.schedule_day)
        instance.schedule_time = validated_data.get('schedule_time', instance.schedule_time)
        instance.save()
        return instance
    

class TheaterHallSerializer(serializers.ModelSerializer):
    class Meta:
        model = TheaterHall
        fields = ('id', 'name', 'image', 'total_seats','vip_seats', 'location')


class CastMemberSerializer(serializers.ModelSerializer):
    # works_at = serializers.PrimaryKeyRelatedField(queryset=TheaterHall.objects.all())
    works_at = TheaterHallSerializer(read_only=True)
    class Meta:
        model = CastMember
        fields = ('id', 'name', 'profile', 'works_at', 'description')

class TheaterSerializer(serializers.ModelSerializer):
    hall = TheaterHallSerializer(read_only = True)
    casts = CastMemberSerializer(many=True, read_only = True)
    schedule = ScheduleSerializer(many=True, read_only = True)
    class Meta:
        model = Theater
        fields = ('id', 'core', 'hall', 'image', 'casts', 'author', 'producer', 'director', 'schedule', 'screen_hour', 'first_aired_on')

class PhotoSerializer(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = Photo
        fields = ['id', 'name', 'price', 'type' ]


class VenueSerializer(serializers.ModelSerializer):
    company = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    address = serializers.CharField(max_length=100)
    duration = serializers.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        model = Venue
        fields = ['id', 'company', 'price', 'address', 'duration']



class CakeSerializer(serializers.Model):
    company = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    layer = serializers.IntegerField()

    class Meta:
        model = Cake
        fields = ['id', 'company', 'price', 'layer'] 