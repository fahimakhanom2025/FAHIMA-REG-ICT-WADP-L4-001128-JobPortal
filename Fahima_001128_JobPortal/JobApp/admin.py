from django.contrib import admin
from JobApp.models import *

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(RecruiterModel)
admin.site.register(JobPostModel)
admin.site.register(JobSeekerModel)
admin.site.register(ApplyJobModel)
