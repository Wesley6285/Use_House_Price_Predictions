from flask import Blueprint,redirect,render_template,url_for,session,request
from dbmodel.databasemodel import dbmodel
from app import db

main=Blueprint("main",__name__)

@main.route("/")
def landingpage():
    content={
        "form":"Fill the Registration Form",
        "callback":"We get back to you Soon!"
    }
    return render_template("index.html",**content)

@main.route("/form_submit",methods=["POST","GET"])
def form_submit():
    content={
        "acknowlegement":"we'll contact you in next two business days",
        "support":"Your Details are saved"
    }
    a=request.form.get("name")
    b=request.form.get("email")
    c=request.form.get("salary_type")
    d=request.form.get("salary")
    e=request.form.get("location")
    f=request.form.get("loanamount")

    user=dbmodel(name=a,email=b,salary_type=c,salary=d,location=e,loan=f)
    db.session.add(user)
    db.session.commit()
    return render_template("formsubmit.html",name=a,email=b,**content)

@main.route("/reset_form",methods=["POST"])
def reset_form():
    session.clear()
    return redirect(url_for("landingpage"))

