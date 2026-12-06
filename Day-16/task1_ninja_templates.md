

## 1.Why do we use HTML templates instead of returning raw HTML strings inside our Python functions?
    -->Using separate HTML templates keeps the frontend design (HTML/CSS) completely separated from the backend Python logic, making the code much cleaner, easier to read, and easier to maintain. It also allows us to reuse layouts and dynamically insert data without cluttering Python functions with long strings of HTML tags.  

    
## 2.​What is the difference between {{ variable }} and {% statement %} in Jinja2 syntax?
    -->{{ variable }} is an expression delimiter used to print or display the value of a variable directly onto the HTML page. {% statement %} is a control-flow delimiter used to write logic inside the template, such as if/else conditions and for loops.