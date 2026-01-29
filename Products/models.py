from django.db import models
import datetime
import os

from django.urls import reverse
from Men_Website.models import *

def getFileName(request, filename):
  now_time = datetime.datetime.now().strftime("%Y%m%d%H:%M:%S")
  new_filename = "%s%s"%(now_time, filename)
  return os.path.join('product', new_filename)

class Product(models.Model):
  product_name    = models.CharField(max_length=100, unique=True)
  slug            = models.SlugField(unique=True, max_length=200)
  description     = models.TextField(max_length=500, blank=True)
  original_price  = models.IntegerField() # MRP
  offer_price     = models.IntegerField()
  main_image      = models.ImageField(upload_to=getFileName)        # main image
  image2          = models.ImageField(upload_to='products/', blank=True, null=True)
  stock           = models.IntegerField()
  is_available    = models.BooleanField(default=True)
  category        = models.ForeignKey(Category, on_delete=models.CASCADE)
  created_date    = models.DateTimeField(auto_now=True)
  modified_date   = models.DateTimeField(auto_now=True)

  def __str__(self):
    return self.product_name
  
  def get_url(self):
        return reverse('product_detail', args=[self.category.slug, self.slug])

