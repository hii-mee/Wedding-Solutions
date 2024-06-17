from django.db import models

DAY_CHOICES = (('Monday', 'Monday'),('Tuesday', 'Tuesday'),('Wednesday', 'Wednesday'),('Thursday', 'Thursday'),('Friday', 'Friday'),('Saturday', 'Saturday'),('Sunday', 'Sunday'))


class Schedule(models.Model):
    schedule_day = models.CharField(max_length=100, choices=DAY_CHOICES)
    schedule_time = models.TimeField()

    def __str__(self) :
        return self.schedule_day
    
    class Meta:
        ordering=('-id',)



class TheaterHall(models.Model):
    name = models.CharField(max_length=300, )
    image = models.ImageField(upload_to='Hall/Image')
    total_seats = models.IntegerField(blank=True, null=True)
    vip_seats = models.IntegerField(blank=True, null=True)
    location = models.CharField(max_length=400)

    def __str__(self) :
        return self.name
    
    class Meta:
        ordering=('-id',)


class CastMember(models.Model):
    name = models.CharField(max_length=300, )
    profile = models.ImageField(upload_to='Cast/Image', blank=True, null=True)
    works_at = models.ForeignKey(TheaterHall, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)

    def __str__(self) :
        return self.name
    
    class Meta:
        ordering=('-id',)


class Theater(models.Model):
    core = models.CharField(max_length=300, )
    hall = models.ForeignKey(TheaterHall, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='Theater/Image')

    casts = models.ManyToManyField(CastMember)
    author = models.CharField(max_length=200, blank=True, null=True)
    producer = models.CharField(max_length=200, blank=True, null=True)
    director = models.CharField(max_length=200, blank=True, null=True)
    
    schedule = models.ManyToManyField(Schedule)
    screen_hour = models.CharField(max_length=30, blank=True, null=True)
    first_aired_on = models.DateField()

    def __str__(self) :
        return self.core
    
    class Meta:
        ordering=('-id',)



class Photo(models.Model):
    company = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=100, choices=(('Studio', 'Studio'), ('Field', 'Field')))



class Venue(models.Model):
    company = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.CharField(max_length=100)
    duration = models.DecimalField(max_digits=10, decimal_places=2)


class Cake(models.Model):
    company = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    layer = models.PositiveIntegerField()
