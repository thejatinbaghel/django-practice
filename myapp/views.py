from django.shortcuts import render, redirect
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello World!")

def home(request):
    return HttpResponse("<h1>Home Page<h1>")

def menuitem(request):
    item = "Cake"
    return HttpResponse("The item is " + item)

def menuitems(request):
    items = {
        "pizza": "Pizza costs Rs. 500",
        "burger": "Burger costs Rs. 70",
        "noodles": "Noodles costs Rs. 110"
    }
    content = "<h1>Menu Items</h1>"
    for item, description in items.items():
        content += f"<li>{item}: {description}</li>"
    return HttpResponse(content)

def greet(request, name):
    return HttpResponse(f"Hello {name}! Welcome to our website.")

def menuitems1(request, dish):
    items = {
        "pizza": "Pizza costs Rs. 500",
        "burger": "Burger costs Rs. 70",
        "noodles": "Noodles costs Rs. 110"
    }
    if dish in items:
        description = items[dish]
        return HttpResponse(f"<h2>{dish}</h2>" + description)
    else:
        return HttpResponse(f"<h2>{dish}</h2>" + "Not found in the Menu")
    
# Dynamic URLs (Query Parameters)
def recipe(request):
    food = request.GET.get('food')
    if not food:
        return HttpResponse(f"Food parameter is missing.", status = 404)
    return HttpResponse(f"Recipe is available for {food}.")

def addition(request):
    value1 = request.GET.get('value1')
    value2 = request.GET.get('value2')
    result = int(value1) + int(value2)
    return HttpResponse(f"Sum of {value1} and {value2} is {result}")

def calculate(request):
    operation = request.GET.get('operation')
    value1 = request.GET.get('value1')
    value2 = request.GET.get('value2')

    try:
        value1 = float(value1)
        value2 = float(value2)
    except ValueError:
        return HttpResponse("Error: 'valuel' and 'value2' must be numeric.")

    if operation == 'add':
        result = value1 + value2
    elif operation == 'subtract':
        result = value1 - value2
    elif operation == 'multiply':
        result = value1 * value2
    elif operation == 'divide':
        if value2 == 0:
            return HttpResponse("Error: Division by zero is not allowed.")
        result = value1 / value2
    else:
        return HttpResponse("Error: Invalid operation. Use add, subtract, multiply, or divide.")
    
    return HttpResponse(f"The result of {operation} operation is: {result}")

# Regular Expressions
def user_profile(request, username):
    return HttpResponse(f"User profile: {username}")

def item_detail(request, item_id):
    return HttpResponse(f"Item ID: {item_id}")

def restro_detail(request, category, subcategory):
    if not subcategory:
       return HttpResponse(f"Category: {category} and Subcategory: <span style='color: red'>Not provided</span>", status = 404)
    return HttpResponse(f"Category: {category} and Subcategory: {subcategory}")

# templates
def aboutus(request):
    return render(request, 'about.html')

#dynamic templates
def menu(request):
    menuitem = {'name': 'noodles'}
    return render(request, 'menu.html', menuitem)

def menu1(request):
    newmenu = [
        {'name': 'Noodles', 'price': 40},
        {'name': 'Pizza', 'price': 100},
        {'name': 'Garlic Bread', 'price': 'Free'}
    ]
    return render(request, 'menu1.html', {'mains': newmenu})

# template inheritance
items = [
        {'name': 'Noodles', 'price': 40, 'details': 'This is Noodles'},
        {'name': 'Pizza', 'price': 100, 'details': 'This is Pizza'},
        {'name': 'Garlic Bread', 'price': 'Free', 'details': 'This is Garlic Bread'}
    ]

def home1(request):
    return render(request, 'home.html')

def about1(request):
    return render(request, 'about.html')

def menuitems1(request):
    return render(request, 'menuitems.html', {'items': items})

def menuitems2(request, item):
    singleItem = {}
    for food in items:
        if(food['name'] == item):
            singleItem = food
            break
    data = {
        "item": singleItem
    }
    return render(request, 'menuitems2.html', data)

# Returning form as HTTP response
from django.middleware.csrf import get_token
def simpleform(request):
    csrf_token = get_token(request)
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        gender = request.POST.get("gender")
        country = request.POST.get("country")
        return HttpResponse(f"Name: {name}\nEmail: {email}\nPassword: {password}\nGender: {gender}\nCountry: {country}")
    else:
        return HttpResponse(f"""
        <form method="POST">
            <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
            <!-- Name field -->
            <label for="name">Name:</label>
            <input type="text" id="name" name="name" required>
            <br><br>

            <!-- Email field -->
            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>
            <br><br>

            <!-- Password field -->
            <label for="password">Password:</label>
            <input type="password" id="password" name="password" required>
            <br><br>

            <!-- Gender field -->
            <label>Gender:</label>
            <input type="radio" id="male" name="gender" value="male">
            <label for="male">Male</label>
            <input type="radio" id="female" name="gender" value="female">
            <label for="female">Female</label>
            <br><br>

            <!-- Country select -->
            <label for="country">Country:</label>
            <select id="country" name="country">
                <option value="india">India</option>
                <option value="usa">USA</option>
                <option value="uk">UK</option>
            </select>
            <br><br>

            <!-- Submit button -->
            <input type="submit" value="Register">
        </form>
    """),

# HTML forms with Django templates
def templateform(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        gender = request.POST.get("gender")
        country = request.POST.get("country")
        if name and email and password and gender and country:
            return HttpResponse("Form submitted successfully.")
    return render(request, 'form.html'),

# Django forms
from .forms import InputForm
def form1(request):
    if request.method == "POST":
        form = InputForm(request.POST)
        if form.is_valid():
            return HttpResponse("Form submitted successfully")
        return render(request, 'form1.html', {'form': form})
    form = InputForm()
    return render(request, 'form1.html', {"form": form}),

# Form validation using customized error message with simple template
def validation(request):
    submitted_details = None
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        name_error = email_error = password_error = None

        if not name:
            name_error = "Name is mandatory"
        if not email:
            email_error = "Email is mandatory"
        if len(password)<6:
            password_error = "Password length must be greater than 6"

        if name_error or email_error or password_error:
            return render(request, 'validation.html', {
            'name': name,
            'email': email,
            'password': password,
            'name_error': name_error,
            'email_error': email_error,
            'password_error': password_error})
        submitted_details = {
            'name': name,
            'email': email,
            'password': password
        }
    return render(request, 'validation.html', {'submitted_details': submitted_details})

def validation1(request):
    submitted_details = None
    if request.method == "POST":
        form = InputForm(request.POST)
        if form.is_valid():
            submitted_details = form.cleaned_data
    else:
        form = InputForm()
    return render(request, 'validation1.html', {'form': form, 'submitted_details': submitted_details})

# Post redirect refresh/get pattern
from django.middleware.csrf import get_token
def prg(request):
    csrf_token = get_token(request)
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        gender = request.POST.get("gender")
        country = request.POST.get("country")
        # return HttpResponse("Form submitted successfully")
        return redirect('success')
    else:
        return HttpResponse(f"""
        <form method="POST">
            <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
            <!-- Name field -->
            <label for="name">Name:</label>
            <input type="text" id="name" name="name" required>
            <br><br>

            <!-- Email field -->
            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>
            <br><br>

            <!-- Password field -->
            <label for="password">Password:</label>
            <input type="password" id="password" name="password" required>
            <br><br>

            <!-- Gender field -->
            <label>Gender:</label>
            <input type="radio" id="male" name="gender" value="male">
            <label for="male">Male</label>
            <input type="radio" id="female" name="gender" value="female">
            <label for="female">Female</label>
            <br><br>

            <!-- Country select -->
            <label for="country">Country:</label>
            <select id="country" name="country">
                <option value="india">India</option>
                <option value="usa">USA</option>
                <option value="uk">UK</option>
            </select>
            <br><br>

            <!-- Submit button -->
            <input type="submit" value="Register">
        </form>
    """)

def success(request):
    return render(request, 'success.html')


from .models import User
def signup(request):
    account_created = False
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = User.objects.create(username=username, email=email, password=password)
        user.save()
        account_created = True
    return render(request, 'signup.html', {'account_created': account_created})

from .forms import SignupForm
def signup1(request):
    account_created = False
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['username']
            user = User.objects.create(username=username, email=email, password=password)
            user.save()
            account_created = True
    else:
        form = SignupForm()
    return render(request, 'signup1.html', {'form': form, 'account_created': account_created}),

# saving data through model form
from .forms import SignupForm1
from .models import User
def signup2(request):
    users = User.objects.all()
    account_created = False
    if request.method == 'POST':
        form = SignupForm1(request.POST)
        if form.is_valid():
            form.save()
            account_created = True
            return render(request, 'signup2.html', {'form': form, 'account_created': account_created})
    else:
        form = SignupForm1()
    return render(request, 'signup2.html', {'form': form, 'users': users})

def delete(request, id):
    user = User.objects.get(pk=id)
    user.delete()
    return redirect('signup2')

def edit(request, id):
    user = User.objects.get(pk=id)
    if request.method == 'POST':
        form = SignupForm1(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('signup2')
    else:
        form = SignupForm1(instance=user)
    return render(request, 'updateform.html', {'form': form, 'user': user})

# model to template
from .forms import Blogpostform
def insertblogpost(request):
    blog_created = False
    if request.method == 'POST':
        form = Blogpostform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            blog_created = True
    else:
        form = Blogpostform()
    return render(request, 'insertblogpost.html', {'form': form, 'blog_created': blog_created})

from .models import Blogpost
def blogposts(request):
    posts = Blogpost.objects.all()
    return render(request, 'blogposts.html', {'posts': posts})

def blog_detail(request, id):
    post = Blogpost.objects.get(pk=id)
    return render(request, 'blogpost_detail.html', {'post': post})

# cookies
def set_cookie(request):
    response = HttpResponse("Cookies has been set")
    response.set_cookie('name', 'Manoj', max_age=30)
    response.set_cookie('marks', 100, max_age=30)
    return response

def get_cookie(request):
    cookie_value1 = request.COOKIES.get('name')
    cookie_value2 = request.COOKIES.get('marks')
    if cookie_value1 or cookie_value2:
        return HttpResponse(f"The cookie values are {cookie_value1} and {cookie_value2}")
    else:
        return HttpResponse("No cookie found")
    
def delete_cookie(request):
    response = HttpResponse("Cookie has been removed")
    response.delete_cookie('name')
    return response

# sessions
def set_session(request):
    request.session['username'] = 'Jatin'
    request.session['email'] = 'jatin@jatin.com'
    return HttpResponse("The session has been set successfully")

def get_session(request):
    username = request.session.get('username', 'Guest')
    email = request.session.get('email', 'guest@guest.com')
    return HttpResponse(f"Welcome {username}. Your email is {email}")

def delete_session(request):
    request.session.flush()
    return HttpResponse("Session data has been deleted")





from .forms import LoginForm
from .models import Users
def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = Users.objects.get(username=username)
            if user.password == password:
                return HttpResponse("You are logged in")
            else:
                return HttpResponse("Incorrect Password")
          
        else:
            return HttpResponse("Invalid form data")
    else:
        form = LoginForm()
        return render(request, 'loginform.html', {'form': form})
    

from .forms import ForgotForm
def forgot(request):
    if request.method == 'POST':
        form = ForgotForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            sec_que = form.cleaned_data['sec_que']
            new_password = form.cleaned_data['password']
            
            user = Users.objects.get(username=username)
            if user.sec_qure == sec_que:
                user.password = new_password 
                user.save()
                return HttpResponse("Password has been changed")
            else:
                return HttpResponse("Wrong answer to security question")
           
        else:
            return HttpResponse("Invalid form data")
    else:
        form = ForgotForm()
        return render(request, 'forgotform.html', {'form': form})
