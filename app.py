from flask import Flask,render_template,request,redirect,url_for

    `app=Flask(name)

    USERNAME="admin"
    PASSWORD="admin123"

    @app.route("/",methods=["GET","POST"])
    def login():
        if request.method=="POST":    
            user=request.form["username"]
            pwd=request.form["password"]
            if user==USERNAME and pwd==PASSWORD:
                return f"<h2>Welcome {user}!</h2>"
            else:
                return f"<h3>Invalid Credential</h3>"
        return render_template("login.html")
    if __name__=="_main":
        app.run(host="0.0.0.0",port="5000")`