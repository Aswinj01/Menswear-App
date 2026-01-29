from django.db import models
import datetime
import os

def getFileName(request, filename):
  now_time = datetime.datetime.now().strftime("%Y%m%d%H:%M:%S")
  new_filename = "%s%s"%(now_time, filename)
  return os.path.join('uploads', new_filename)

class Category(models.Model):
  category_name = models.CharField(max_length=150,null=False, blank=False)
  slug = models.SlugField(unique=True, blank=True, max_length=100)
  image = models.ImageField(upload_to=getFileName, null=True, blank=True)
  status = models.BooleanField(default=False, help_text="0-show, 1-hidden")
  show_in_navbar = models.BooleanField(default=True)
  created_at = models.DateTimeField(auto_now_add=True)


  class Meta:
    verbose_name = 'category'
    verbose_name_plural = 'categories'

  def __str__(self):
    return self.category_name

