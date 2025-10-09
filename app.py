#Build Dynamic URL
#Flask Variable Rule & URL Binding

from flask import Flask, redirect, url_for

app = Flask(__name__)


#default 
@app.route('/')
def welcome():
    return 'Welcome to Dynamic Routing'


#route for success with score
@app.route('/success/<int:score>')
def success(score):
    return "Congrats! you can access this page " + str(score)

#route for fail with score
@app.route('/fail/<int:score>')
def fail(score):
    return "Sorry! you can't access this page " + str(score)


## score check for quiz 
@app.route('/results/<int:marks>')
def results(marks):
    result=""  #error was here - we completely missed the quotation - python is case sensitive language afterall :)
    # wee need to have same quotation either single or double here and below in results variable....
    if marks < 50:
        result = 'fail'
    else:
        result = 'success'
    return redirect(url_for(result, score=marks))


if __name__ == "__main__":
    app.run(debug=True)