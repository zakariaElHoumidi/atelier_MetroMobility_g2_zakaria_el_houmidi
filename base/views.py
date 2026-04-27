from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import logout


class HomeView(View):
    def get(self, request):
        return render(request, 'base/home.html', {})