from django.db import models

# Create your models here.
class Membership(models.Model):
    type = models.CharField(max_length=100)
    price = models.IntegerField()
    duration = models.DurationField(help_text='duration in months')

    def __str__(self):
        return self.name
    



class Gym(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    city = models.CharField(max_length=100)
    membership = models.ForeignKey(
        Membership,
        on_delete=models.CASCADE
    )

    class Meta:
        verbose_name = "Member"
        verbose_name_plural = "Members"

    def __str__(self):
        return self.name

    def __str__(self):
        return self.name
    


    