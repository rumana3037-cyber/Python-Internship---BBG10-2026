
## 1.​What problem do decorators solve, and why are they better than editing every function manually?
    -->Decorators allow you to add reusable extra behavior (like logging, timing, or input validation) to existing functions without modifying their internal source code. This is much better than editing every function manually because it prevents code duplication, keeps core function logic clean, and lets you apply or remove features in one place.
      
## 2.​What is the difference between @decorator and writing func = decorator(func)?
-->Both do the exact same thing under the hood—wrapping func inside decorator and reassigning the name func to the wrapped version. @decorator is simply Python's cleaner "syntactic sugar" placed right above def func(): so you don't have to manually reassign the function after defining it.