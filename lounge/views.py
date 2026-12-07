from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


def login_view(request):
    if request.user.is_authenticated:
        return redirect("lounge_dashboard")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("lounge_dashboard")

        messages.error(request, "Invalid username or password.")

    return render(request, "login.html")


@login_required
def lounge_dashboard(request):
    return render(request, "dashboard.html", {"member": request.user})


def logout_view(request):
    logout(request)
    return redirect("login")