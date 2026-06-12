from fastapi import FastAPI

app=FastAPI()


@app.get("/")
def greeting():
    return "this is my demo"

# names=["rehana","anuja"]

# @app.get("/names")
# def show_names(names):
#     for i in range(0,len(names)-1):
#         return names[i]