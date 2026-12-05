How to run the project?
    Activating virtual environment:
        .venv/Scripts/activate.bat

    Run the following command in the terminal to start the project:
        python manage.py runserver
    This will start the Django project. Use Postman to access the endpoints. The base URL of the application is http://localhost:8000

Endpoints:
    Reporter endpoint:
        1) GET /api/reporters 
            This endpoint shows all the reporters.
            URL: http://localhost:8000/issues/api/reporters/
        2) GET  /api/reporters/?id=<int> 
            This endpoint is used to get a single reporter by ID.
            URL: http://localhost:8000/issues/api/reporters/?id=<int>
            Example: http://localhost:8000/issues/api/reporters/?id=1
        3) POST /api/reporters
            This endpoint is used to create a new reporter
            URL: http://localhost:8000/issues/api/reporters/
            Request body:
                {
                    "id": <int:id>,
                    "name": <string>,
                    "email":<string>,
                    "team":<string>
                }
            Example: 
                {
                    "id": 1,
                    "name": "aaa",
                    "email": "aaa@gmail.com",
                    "team": "Developer"
                }
    
    Issues endpoint:
        1) GET /api/issues/
            This endpoint is used to get all issues.
            URL: http://localhost:8000/issues/api/issues/
        2) GET /api/issues/?id=<int>
            This endpoint is used to get a single issue by ID
            URL: http://localhost:8000/issues/api/issues/?id=<int>
            Example: http://localhost:8000/issues/api/issues/?id=1
        3) GET /api/issues/?status=<string>
            This endpoint is get issues filtered by status
            URL: http://localhost:8000/issues/api/issues/?status=<string>
            Example: http://localhost:8000/issues/api/issues/?status=open
        4) POST /api/issues
            This endpoint is used to create a new issue.
            URL: http://localhost:8000/issues/api/issues/
            Request body:
               {
                    "id": <int>,
                    "title": <string>,
                    "description": <string>,
                    "status": <string>,
                    "priority": <string>,
                    "reporter_id": <int>
                }
            Example:
                {
                    "id": 1,
                    "title": "Pipeline not found",
                    "description": "Somehow deleted",
                    "status": "open",
                    "priority": "low",
                    "reporter_id": 1
                }

About design decisions:
    I made use of class APIView to have a organized code as the same URL is used by more than one endpoints. This gives a clean view and easy way to understand the code. This also reduces the need to declare more URLs in urls.py file and maintain them.

Screenshots:
    Refer Screenshots folder.