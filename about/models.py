from django.db import models
from basic.base_model import BaseModel
from basic.mixins import FileCleanupMixin

# Create your models here.


class CompanyTimeline(BaseModel):
    """'This model is for the "Growth Path" section on our "About Us" page.'"""
    
    title = models.CharField(max_length=55, null=False, blank=False, verbose_name='عنوان')
    description = models.CharField(max_length=200, null=False, blank=False, verbose_name='توضیحات')
    date = models.CharField(max_length=11, null=False, blank=False, verbose_name='تاریخ', help_text='تاریخ رو فقط قسمت سالش رو بزار مثلا 1383 و اگر هم خواستی میتونی به صورت کامل بزاری')
    emoji = models.CharField(max_length=10, null=False, blank=True, verbose_name='ایموجی', help_text='این رو حتما بزار با تشکر ')
    
    
    def __str__(self):
        return self.title
    
    
    class Meta:
        db_table = 'company_timelines'
        db_table_comment = 'This table is for the "Growth Path" section on our "About Us" page.'
        ordering = ['is_active',]
        

class TeamRole(BaseModel):
    """This model is used for team roles."""
    
    name = models.CharField(max_length=155, null=False, blank=False, verbose_name='نقش های مجموعه')
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'tema_roles'
        db_table_comment = 'This table is used for team roles.'
        ordering = ['is_active',]
        

class Skill(BaseModel):
    """This model is used for skills."""
    
    name = models.CharField(max_length=155, null=False, blank=False, verbose_name='مهارت')
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'skills'
        db_table_comment = 'This table is used for skills.'
        ordering = ['is_active',]
        
        
class TeamMember(FileCleanupMixin, BaseModel):
    """This table is used for team members."""
    
    full_name = models.CharField(max_length=150, null=False, blank=False, verbose_name='نام و نام خانوادگی')
    role = models.ForeignKey(TeamRole, on_delete=models.SET_DEFAULT, null=False, blank=False, default='عضوی از مجموعه', verbose_name='نفش فرد')
    skill = models.ManyToManyField(Skill, blank=False, verbose_name='مهارت های فرذ',)
    description = models.CharField(max_length=512, null=True, blank=True, verbose_name='دباره فرد')
    linkedin = models.URLField(max_length=1024, null=True, blank=True, verbose_name='آدرس لینکدین فرد')
    image = models.ImageField(upload_to='team_member/image', null=False, blank=False, help_text='عکس حتما باید در ابعاد 325 در 244 باشه ')
    
    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'tema_members'
        db_table_comment = 'This table is used for team members.'
        ordering = ['is_active',]
        