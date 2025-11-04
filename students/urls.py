from django.contrib import admin
from django.urls import path
from .views import all_student,sample
urlpatterns = [
    path('',all_student),
    path('sample/',sample,name='sample')
]
