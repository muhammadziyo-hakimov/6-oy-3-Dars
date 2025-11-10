from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class House(models.Model):
    title = models.CharField(max_length=150)
    image = models.FileField(upload_to="images/house")
    desc = models.TextField()
    price = models.PositiveSmallIntegerField()
    cat = models.ForeignKey(Category, on_delete=models.CASCADE)
    bed_r = models.PositiveSmallIntegerField(default=1)
    bath_r = models.PositiveSmallIntegerField(default=1)
    area = models.PositiveSmallIntegerField()
    floor = models.PositiveSmallIntegerField()
    rooms = models.PositiveSmallIntegerField(default=3)
    parking = models.PositiveSmallIntegerField(default=0)
    recommended =  models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    


class About(models.Model):
    title = models.CharField(max_length=200)
    image = models.FileField(upload_to="images/about")

    def __str__(self):
        return self.title
    

class Q_A(models.Model):
    que = models.CharField(max_length=200)
    ans = models.TextField()

    def __str__(self):
        return self.que

