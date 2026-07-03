from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views
from .forms import SignInForm

app_name = 'tasks'

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', LoginView.as_view(template_name='tasks/signin.html', authentication_form=SignInForm), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('tasks/pending/', views.tasks_pending, name='tasks_pending'),
    path('tasks/completed/', views.tasks_completed, name='tasks_completed'),
    path('tasks/nueva/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('tasks/<int:pk>/editar/', views.task_update, name='task_update'),
    path('tasks/<int:pk>/completar/', views.task_complete, name='task_complete'),
    path('tasks/<int:pk>/eliminar/', views.task_delete, name='task_delete'),
]
