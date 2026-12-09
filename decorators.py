def outer(func):
    def inner(*args, **kwargs):
        print("-------program started-------")
        try:
            return func(*args,**kwargs)
        finally:
            print("---------program finished---------")
    return inner
