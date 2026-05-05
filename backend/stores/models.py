from django.db import models
from django.utils import timezone

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    objects = ActiveManager()
    all_objects = models.Manager()

    def soft_delete(self):
        self.deleted_at = timezone.now()
        self.save()

    def restore(self):
        self.deleted_at = None
        self.save()

    def delete(self, *args, **kwargs):
        self.soft_delete()

    class Meta:
        abstract = True

class Store(BaseModel):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)

    lat = models.FloatField()
    lng = models.FloatField()

    district = models.CharField(max_length=100, null=True, blank=True)
    province = models.CharField(max_length=100, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)

    category = models.CharField(max_length=100, default="Polleria")
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "stores"

class Offer(BaseModel):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    description = models.TextField()
    status = models.BooleanField(default=True)

    store = models.ForeignKey(
        Store,
        on_delete=models.CASCADE,
        related_name="offers"
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = "offers"