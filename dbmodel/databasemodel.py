from app import db

class dbmodel(db.Model):
    __tablename__="userinputs"
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100))
    email=db.Column(db.String(100))
    salary_type=db.Column(db.String(100))
    salary=db.Column(db.String(100))
    location=db.Column(db.String(100))
    loan=db.Column(db.String(100))