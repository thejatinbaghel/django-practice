from django.urls import path, re_path
from . import views
urlpatterns = [
    path('hello/', views.hello),
    path('home/', views.home),
    path('dish/', views.menuitem),
    path('dishes/', views.menuitems),

    # Dynamic URLs (Router Parameters)
    path('greet/<str:name>', views.greet),
    path('dishes1/<str:dish>', views.menuitems1),

    # Dynamic URLs (Query Parameters)
    path('recipe/', views.recipe),
    path('addition/', views.addition),
    path('calculate/', views.calculate),

    # Regular Expressions
    re_path(r'^user/(?P<username>[a-zA-Z]*)/?$', views.user_profile),
    re_path(r'^item/(?P<item_id>[\w-]+)/$', views.item_detail),
    re_path(r'^restaurant/(?P<category>[\w\s%&-]+)/(?P<subcategory>[\w-]*)/?$', views.restro_detail),

    # templates
    path('aboutus/', views.aboutus),

    # dynamic templates
    path('menu/', views.menu),
    path('menu1', views.menu1),

    # template inheritance
    path('home1/', views.home1, name= 'home1'),
    path('about1/', views.about1, name= 'about1'),
    path('menuitems1/', views.menuitems1, name= 'menuitems1'),
    path('menuitems1/<str:item>', views.menuitems2, name= 'menuitems2'),

    # Returning form as HTTP response
    path('simpleform/', views.simpleform),

    # HTML forms with Django templates
    path('templateform/', views.templateform),

    # Django forms
    path('form1/', views.form1),

    # Form validation using customized error message with simple template
    path('validation/', views.validation),
    path('validation1/', views.validation1),

    # Post redirect refresh/get pattern
    path('prg/', views.prg),
    path('success/', views.success, name='success'),

    # Signup example 1
    path('signup/', views.signup, name='signup'),

    # Signup example 2
    path('signup1/', views.signup1, name='signup1'),

    # saving data through model form
    path('signup2/', views.signup2, name='signup2'),

    path('delete/<int:id>', views.delete, name='delete'),

    path('edit/<int:id>', views.edit, name='edit'),

    # model to template
    path('insertblogpost/', views.insertblogpost),
    path('blogposts/', views.blogposts, name='blogposts'),
    path('blogpost/<int:id>', views.blog_detail, name='blog_detail'),

    # cookies
    path('set-cookie', views.set_cookie),
    path('get-cookie', views.get_cookie),
    path('delete-cookie', views.delete_cookie),

    # sessions
    path('set-session', views.set_session),
    path('get-session', views.get_session),
    path('delete-session', views.delete_session),








    path('login', views.login),
    path('forgot', views.forgot)
    

]                                                               