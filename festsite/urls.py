from django.urls import path
from fest.views import *
urlpatterns=[path("",home,name="home"),path("events/",events,name="events"),path("events/<slug:slug>/",event_detail,name="event_detail"),path("about/",about,name="about"),path("schedule/",schedule,name="schedule"),path("contact/",contact,name="contact")]
