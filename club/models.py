from django.db import models

class Membership(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    features = models.JSONField(blank=True, default=list)
    image = models.ImageField(
        upload_to='memberships/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title

class Booking(models.Model):
    membership = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(
        max_length=20, default='active'
    )

    def __str__(self):
        return f"{self.membership} - {self.date} {self.time}"
