from django.http import HttpResponse
from django.shortcuts import render, redirect
<<<<<<< HEAD
from .ctl.welcome_ctl import WelcomeCtl
from .ctl.login_ctl import LoginCtl
from .ctl.registration_ctl import RegistrationCtl
from .ctl.user_ctl import UserCtl
from .ctl.user_list_ctl import UserListCtl
from .ctl.role_ctl import RoleCtl
from .ctl.role_list_ctl import RoleListCtl
from .ctl.college_ctl import CollegeCtl
from .ctl.college_list_ctl import CollegeListCtl
from .ctl.student_ctl import StudentCtl
from .ctl.student_list_ctl import StudentListCtl
from .ctl.course_ctl import CourseCtl
from .ctl.course_list_ctl import CourseListCtl
from .ctl.faculty_ctl import FacultyCtl
from .ctl.faculty_list_ctl import FacultyListCtl
from .ctl.subject_ctl import SubjectCtl
from .ctl.subject_list_ctl import SubjectListCtl
from .ctl.marksheet_ctl import MarksheetCtl
from .ctl.marksheet_list_ctl import MarksheetListCtl
=======

from .service.user_service import UserService
from .utility.data_validator import DataValidator


def test_ors(request):
    return HttpResponse('<h1>ORS APP</h1>')

>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb

def welcome(request):
    return render(request, 'welcome.html')


<<<<<<< HEAD
def user_logout(request):
    request.session['first_name'] = None
    request.session.flush()
    return redirect('/ors/Login/')


def action(request, page, id=0):
    if 'favicon.ico' in request.path:
        return HttpResponse(status=204)
    ctl_name = page + "Ctl()"
    ctl_obj = eval(ctl_name)
    return ctl_obj.execute(request, id)
=======
def user_signup(request):
    form = {}
    form['message'] = ''
    form['error'] = False
    form['input_error'] = {}
    form['input_error']['error'] = False

    if request.method == "GET":
        return render(request, 'registration.html', {'form': form})

    if request.method == "POST":
        form['first_name'] = request.POST.get('firstName', '')
        form['last_name'] = request.POST.get('lastName', '')
        form['login_id'] = request.POST.get('loginId', '')
        form['password'] = request.POST.get('password', '')
        form['dob'] = request.POST.get('dob', '')
        form['address'] = request.POST.get('address', '')

        if (DataValidator.is_null(form['first_name'])):
            form['input_error']['first_name'] = 'First Name is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['last_name'])):
            form['input_error']['last_name'] = 'Last Name is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['login_id'])):
            form['input_error']['login_id'] = 'Login ID is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['password'])):
            form['input_error']['password'] = 'Password is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['dob'])):
            form['input_error']['dob'] = 'DOB is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['address'])):
            form['input_error']['address'] = 'Address is required'
            form['input_error']['error'] = True

        if form['input_error']['error']:
            return render(request, 'registration.html', {'form': form})

        try:
            UserService().add(form)
            form['error'] = False
            form['message'] = 'User Registration Sucessfully..!!'
        except Exception as e:
            form['error'] = True
            form['message'] = str(e)

        # print('form =', form)

        return render(request, 'registration.html', {'form': form})


def user_signin(request):
    form = {}
    form['message'] = ''
    form['input_error'] = {}
    form['input_error']['error'] = False

    if request.method == "GET":
        return render(request, 'login.html', {'form': form})

    if request.method == "POST":
        form['login_id'] = request.POST.get('loginId', '')
        form['password'] = request.POST.get('password', '')

        if (DataValidator.is_null(form['login_id'])):
            form['input_error']['login_id'] = 'Login ID is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['password'])):
            form['input_error']['password'] = 'password is required'
            form['input_error']['error'] = True

        if form['input_error']['error']:
            return render(request, 'login.html', {'form': form})

        user_list = UserService().authenticate(form['login_id'], form['password'])

        if user_list:
            request.session['first_name'] = user_list[0].get('first_name')
            # return render(request, 'welcome.html', {'first_name': user_list[0].get('first_name')})
            return redirect('/ors/welcome/')
        else:
            form['error'] = True
            form['message'] = 'Login ID & Password Invalid'
            # form['message'] = 'User Login Sucessfully..!!'

        # print('form =', form)

        return render(request, 'login.html', {'form': form})


def user_logout(request):
    request.session['first_name'] = None
    request.session.flush()
    return redirect('/ors/signin/')


def test_list(request):
    list = [
        {"id": 1, "first_name": "Rakesh", "last_name": "panchal", "email": "rakesh@gmail.com", "password": "12345"},
        {"id": 2, "first_name": "harsh", "last_name": "parmar", "email": "harsh@gmail.com", "password": "12345"},
        {"id": 3, "first_name": "raj", "last_name": "thakur", "email": "raj@gmail.com", "password": "12345"},
        {"id": 4, "first_name": "rahul", "last_name": "sharma", "email": "rahul@gmail.com", "password": "12345"},
        {"id": 5, "first_name": "amit", "last_name": "verma", "email": "amit@gmail.com", "password": "12345"}
    ]

    return render(request, "test_list.html", {"list": list})


def user_list(request):
    form = {}
    form['page_no'] = 1
    form['page_size'] = 5
    form['list'] = []

    if request.method == "GET":
        form['list'] = UserService().search(form)
        form['index'] = (form['page_no'] - 1) * form['page_size']
        form['disable_previous'] = form['page_no'] == 1
        form['disable_next'] = len(form['list']) < 5e33

        return render(request, "user_list.html", {"form": form})

    if request.method == "POST":
        if request.POST.get('operation', '') == "next":
            form['page_no'] = int(request.POST.get('pageNo', 1))
            form['page_no'] += 1
        if request.POST.get('operation', '') == "previous":
            form['page_no'] = int(request.POST.get('pageNo', 1))
            form['page_no'] -= 1
        if request.POST.get('operation', '') == "search":
            form['page_no'] = 1
            form['first_name'] = request.POST.get('firstName', '')

        form['list'] = UserService().search(form)
        form['index'] = (form['page_no'] - 1) * form['page_size']
        form['disable_previous'] = form['page_no'] == 1
        form['disable_next'] = len(form['list']) < 5

        return render(request, "user_list.html", {"form": form})


def delete_user(request, id=0):
    UserService().delete(id)
    return redirect('/ors/list/')


def user_save(request, id=0):
    form = {}
    form['message'] = ''
    form['error'] = False
    form['input_error'] = {}
    form['id']=0
    form['input_error']['error'] = False

    if request.method == "GET":
        if id > 0:
            user_service = UserService()
            user_data = user_service.get(id)
            form['id'] = user_data[0].get('id')
            form['first_name'] = user_data[0].get('first_name')
            form['last_name'] = user_data[0].get('last_name')
            form['login_id'] = user_data[0].get('login_id')
            form['password'] = user_data[0].get('password')
            form['dob'] = user_data[0].get('dob').strftime('%Y-%m-%d')
            form['address'] = user_data[0].get('address')

        return render(request, 'user.html', {'form': form})

    if request.method == "POST":

        operation = request.POST.get('operation', '')

        if operation == 'save' or operation == 'update':

            # form['id'] = int(request.POST.get('id', 0))
            form['id'] = int(request.POST.get('id',0))
            form['first_name'] = request.POST.get('firstName', '')
            form['last_name'] = request.POST.get('lastName', '')
            form['login_id'] = request.POST.get('loginId', '')
            form['password'] = request.POST.get('password', '')
            form['dob'] = request.POST.get('dob', '')
            form['address'] = request.POST.get('address', '')

            if (DataValidator.is_null(form['first_name'])):
                form['input_error']['first_name'] = 'First Name is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['last_name'])):
                form['input_error']['last_name'] = 'Last Name is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['login_id'])):
                form['input_error']['login_id'] = 'Login ID is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['password'])):
                form['input_error']['password'] = 'Password is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['dob'])):
                form['input_error']['dob'] = 'DOB is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['address'])):
                form['input_error']['address'] = 'Address is required'
                form['input_error']['error'] = True

            if form['input_error']['error']:
                return render(request, 'user.html', {'form': form})

            if operation == 'save':
                try:
                    UserService().add(form)
                    form['error'] = False
                    form['message'] = 'User Added Successfully...!!!'
                except Exception as e:
                    form['error'] = True
                    form['message'] = str(e)

                return render(request, 'user.html', {'form': form})

            elif operation == 'update':

                try:
                    UserService().add(form)
                    form['error'] = False
                    form['message'] = 'User Update Successfully...!!!'
                except Exception as e:
                    form['error'] = True
                    form['message'] = str(e)

                return render(request, 'user.html', {'form': form})

        elif operation == "reset":
            return redirect('/ors/save/')

        elif operation == "list":
            return redirect('/ors/list/')
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb
