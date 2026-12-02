from django.db import models
from basic.base_model import BaseModel

# Create your models here.


class CompanyTimeline(BaseModel):
    """'This model is for the "Growth Path" section on our "About Us" page.'"""
    
    title = models.CharField(max_length=55, null=False, blank=False, verbose_name='عنوان')
    description = models.CharField(max_length=200, null=False, blank=False, verbose_name='توضیحات')
    data = models.CharField(max_length=11, null=False, blank=False, verbose_name='تاریخ', help_text='تاریخ رو فقط قسمت سالش رو بزار مثلا 1383 و اگر هم خواستی میتونی به صورت کامل بزاری')
    emoji = models.CharField(max_length=10, null=False, blank=True, verbose_name='ایموجی', help_text='این رو حتما بزار با تشکر ')
    
    
    def __str__(self):
        return self.title
    
    
    class Meta:
        db_table = 'company_timelines'
        db_table_comment = 'This table is for the "Growth Path" section on our "About Us" page.'
        ordering = ['is_active',]