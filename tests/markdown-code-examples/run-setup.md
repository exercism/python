# Shared Setup

[comment]: # (python-check: run)

```python
number = 1
def current_number():
    return number
print("setup output must not corrupt worker results")
```

```python
>>> number = 4
>>> current_number()
4
```
