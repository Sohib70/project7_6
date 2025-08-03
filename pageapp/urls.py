from django.urls import path
from .views import mah_list,mah_create,mah_detail,mah_update,mah_delete

# from .views import ListCreateGenApiView,DetailUpdateDeleteGenApiView

# from .views import ListCreateMixins,DetailUpdateDeleteMixins

urlpatterns = [

    # path('',ListCreateMixins.as_view()),
    # path("u/<int:pk>/",DetailUpdateDeleteMixins.as_view())

    # path('',ListCreateGenApiView.as_view(),name='list'),
    # path("u/<int:pk>/",DetailUpdateDeleteGenApiView.as_view(),name="u")

    path("",mah_list,name="list"),
    path("create/",mah_create,name="create"),
    path("detail/<int:pk>/",mah_detail,name='detail'),
    path("update/<int:pk>/",mah_update,name='update'),
    path("delete/<int:pk>/",mah_delete,name='delete')

]