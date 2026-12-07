# Members-Only Lounge Dashboard

**Course:** NTC_PC15 – Python Programming 2 w/ Lab  
**Institution:** National Teachers College  
**Topic:** Week 15 – User Authentication & Security

## Overview

The Members-Only Lounge Dashboard is a Django web application that allows only registered users to access a private dashboard. It uses Django's built-in authentication system to handle user login, manage sessions, and protect pages from visitors who are not logged in.

The project also includes custom login and logout pages to make the application easier to use.

## Features

- **Custom Login Page (`/login/`):** Allows users to enter their username and password. Django's `authenticate()` checks the credentials, while `login()` starts their session. The form also uses CSRF protection for added security.
- **Protected Dashboard (`/lounge/`):** Only logged-in users can access the dashboard. The `@login_required` decorator automatically redirects visitors who are not authenticated to the login page.
- **Logout Function (`/logout/`):** Allows users to safely end their current session using Django's `logout()` function. After logging out, they are redirected to the login page.

## Project Structure

The project files are organized into folders to make the application easier to understand and maintain.

```text
lounge_project/
├── manage.py
├── lounge_project/
│   ├── settings.py       # Main settings and authentication configuration
│   └── urls.py           # Main URL configuration
├── lounge/
│   ├── views.py          # Handles login, dashboard, and logout functions
│   └── urls.py           # Contains the app's URL routes
└── templates/
    ├── login.html        # Displays the custom login form
    └── dashboard.html    # Displays the private members-only dashboard
```

## Setup and Installation (Windows PowerShell)

Follow these steps to set up and run the project on your computer.

**1. Clone or open the project folder**

If you are getting the project from GitHub, clone the repository and open its folder:

```powershell
git clone https://github.com/<your-username>/<your-repo-name>.git
cd lounge_project
```

Replace `<your-username>` and `<your-repo-name>` with your actual GitHub details.

**2. Install Django**

Install Django using the following command if it is not yet installed:

```powershell
py -m pip install django
```

**3. Apply database migrations**

Prepare the database by running:

```powershell
py manage.py migrate
```

**4. Create a test user account**

Create an administrator account that you can use to log in to the application:

```powershell
py manage.py createsuperuser
```

Follow the prompts to enter your username, email, and password.

**5. Start the development server**

Run the following command to launch the application:

```powershell
py manage.py runserver
```

## Usage and Verification

You can test the authentication features by following these steps:

1. Open `http://127.0.0.1:8000/lounge/` while logged out. You should automatically be redirected to the login page.
2. Enter the username and password of your test account to sign in.
3. After logging in successfully, you should be able to access the Members-Only Lounge Dashboard.
4. Click **Log Out** to end your session.
5. Try opening `/lounge/` again. You should be redirected to the login page because your session has already ended.

These steps help verify that the login, dashboard protection, and logout functions are working properly.
