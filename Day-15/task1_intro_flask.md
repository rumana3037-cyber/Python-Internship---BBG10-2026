## Explain in your own words (2-3 sentences):


## 1.What does a web server do?
    A web server listens for incoming HTTP requests from clients (like web browsers) and sends back the requested responses, such as HTML pages, text, or JSON data. It acts as the bridge that receives a user's URL request, runs the corresponding backend logic, and delivers the result to their screen.

## 2.What is the purpose of @app.route("/") in a Flask application?
    @app.route("/") is a decorator that maps the root URL (/ or the homepage) of a website to a specific Python function. When a user visits the base address of the application in a browser, Flask automatically executes that connected function and displays its returned output.