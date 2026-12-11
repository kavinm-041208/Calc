EX.06 - DESIGN OF A STANDARD CALCULATOR

PROJECT CONTENTS
- calculator_project/: Django project configuration
- calculator_app/: Calculator application
- calculator_app/templates/calculator_app/calculator.html: HTML, CSS and JavaScript calculator

HOW TO RUN IN VS CODE / TERMINAL
1. Extract the ZIP folder.
2. Open the extracted Ex06_Standard_Calculator folder in VS Code.
3. Open the terminal in that folder.
4. Install Django:
      python -m pip install -r requirements.txt
5. Start the Django development server:
      python manage.py runserver
6. Open this address in your browser:
      http://127.0.0.1:8000/

CALCULATOR OPERATIONS
Addition (+), subtraction (-), multiplication (*), division (/), and modulus (%).

NOTE
This project uses Django to serve the calculator webpage. The calculator operations
are performed in the browser using JavaScript. The Django admin interface is available
at http://127.0.0.1:8000/admin/ after creating a superuser with:
      python manage.py createsuperuser
