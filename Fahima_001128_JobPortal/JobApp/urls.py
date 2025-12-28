from django.urls import path
from JobApp.views import *

urlpatterns = [
    #Authentication URLs
    path('register/',registerPage, name='register'),
    path('',loginPage, name='login'),
    path('logout/',logoutPage, name='logout'),
    
    # Dashboard and Profile URLs
    path('dashboard/',dashboardPage, name='dashboard'),
    path('profile/',profile,name='profile'),
    path('update-profile/',update_profile, name='update_profile'),
    
    # Job URLs
    path('job-list/',job_list, name='job_list'),
    path('add-job/',add_job, name='add_job'),
    path('update-job/<int:job_id>/',update_job, name='update_job'),
    path('delete-job/<int:job_id>/',delete_job, name='delete_job'),
      
    # Apply Job URLs
    path('apply-job/<int:job_id>/',applied_job, name='applied_job'),
    path('my-applications/',my_application,name='my_application'),
    
    # Recruiter URLs
    path('applicant-list/<int:job_id>/',applicant_list,name='applicant_list'),
    path('shortlisted/<int:applied_id>/',shortlisted, name='shortlisted'),
    path('rejected/<int:applied_id>/',rejected, name='rejected'),
]