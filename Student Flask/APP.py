from flask import Flask, request, render_template

app=Flask(__name__)

@app.route('/',methods=["post",'get'])
def home():
    if request.method=='POST':
        name=request.form["name"]
        rno=request.form["rno"]
        gender=request.form["gender"]
        age=request.form["age"]
        dept=request.form["dept"]
        return render_template('welcome.html',name=name,age=age,rno=rno,dept=dept,gender=gender)
    return render_template('hi.html')
if __name__=="__main__":
    app.run(debug=True)
