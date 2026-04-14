from django.db import models

class Airport(models.Model):
    name = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name


class Route(models.Model):
    from_airport = models.ForeignKey(Airport, related_name='from_routes', on_delete=models.CASCADE)
    to_airport = models.ForeignKey(Airport, related_name='to_routes', on_delete=models.CASCADE)
    distance = models.IntegerField()

    def __str__(self):
        return f"{self.from_airport} → {self.to_airport} ({self.distance} km)"