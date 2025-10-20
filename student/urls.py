from django.urls import path, include
from .views import *

urlpatterns = [
    path("", student_index, name='students'),
    path("create/", create_student, name='student_create'),
    path("<int:student_id>/", select_student, name='student_detail'),
    path("<int:student_id>/update/", update_student, name='student_update'),
    path("<int:student_id>/delete/", delete_student, name='student_delete'),
    # student-course actions
    path("<int:student_id>/add-course/", add_course_to_student, name='student_add_course'),
    path("<int:student_id>/remove-course/<int:course_id>/", remove_course_from_student, name='student_remove_course'),

    # course CRUD
    path("courses/", course_list, name='courses'),
    path("courses/create/", course_create, name='course_create'),
    path("courses/<int:course_id>/", course_detail, name='course_detail'),
    path("courses/<int:course_id>/update/", course_update, name='course_update'),
    path("courses/<int:course_id>/delete/", course_delete, name='course_delete'),
]

# media serving moved to project-level urls (teach/urls.py)