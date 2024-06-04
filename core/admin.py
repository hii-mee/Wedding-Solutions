from django.contrib import admin

from .models import *
from django.apps import apps

models = apps.get_app_config('core').get_models()

for model in models:
    admin.site.register(model)

from django.contrib.auth.models import Group
admin.site.unregister(Group)