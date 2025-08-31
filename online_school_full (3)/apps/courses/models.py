from django.db import models
from django.conf import settings
from django.utils.text import slugify
class Department(models.Model):
    name=models.CharField(max_length=100,unique=True)
    slug=models.SlugField(unique=True)
    def save(self,*a,**kw):
        if not self.slug: self.slug=slugify(self.name)
        return super().save(*a,**kw)
class Course(models.Model):
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    department=models.ForeignKey(Department,on_delete=models.PROTECT)
    title=models.CharField(max_length=150)
    description=models.TextField()
    price=models.DecimalField(max_digits=8,decimal_places=2,default=0)
    status=models.CharField(max_length=12,choices=[('DRAFT','Draft'),('PUBLISHED','Published')],default='PUBLISHED')
    created_at=models.DateTimeField(auto_now_add=True)
