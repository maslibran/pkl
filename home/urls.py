from django.urls import path


from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('news/', views.news, name='news'),
    path('profil/', views.profil, name='profil'),
    path('structure/', views.structure, name='structure'),
    path('programs/', views.programs, name='programs'),
    path('visi-misi/', views.visimisi, name='visimisi'),
    path('galeri/', views.galeri, name='galeri'),
    path('news/<int:news_id>/', views.newsitem, name='newsitem'),
    path('admission/', views.admission, name='admission'),
]
