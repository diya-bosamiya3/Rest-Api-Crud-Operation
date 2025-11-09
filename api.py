from flask import Flask,jsonify,request
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
db=SQLAlchemy(app)

class UserModel(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(80),unique=True,nullable=False)
    email=db.Column(db.String(80),unique=True,nullable=False)

    def to_dict(self):
        return f"User(name={self.name},email={self.email})"
    
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return jsonify({"message":"Welcome to Travel API"})

@app.route('/trial',methods=["GET"])
def get_trials():
    usermodel=UserModel.query.all()

    return jsonify([usermodel.to_dict()]for UserModel in usermodel)

@app.route('/trail/<int:usermodel_id>',methods=["GET"])
def get_trail(usermodel_id):
    usermodel=UserModel.query.get(usermodel_id)
    if usermodel:
        return jsonify(usermodel.to_dict())
    else:
        return jsonify({"message":"Error in getting specific id"}),404
    
@app.route('/trial',methods=["POST"])
def add_trail():
    data=request.get_json()
    new_usermodel=UserModel(name=data["name"],
                            email=data["email"])
    db.session.add(new_usermodel)
    db.session.commit()
    return jsonify(new_usermodel.to_dict()),201

@app.route('/trail/<int:usermodel_id>',methods=["PUT"])
def update_trail(usermodel_id):
    data=request.get_json()
    usermodel=UserModel.query.get(usermodel_id)
    if usermodel:
        usermodel.name=data.get("name",usermodel.name),
        usermodel.email=data.get("email",usermodel.email)
        db.session.commit()
        return jsonify(usermodel.to_dict())
    else:
        return jsonify({"message":"Error in getting specific id"}),404

@app.route('/trail/<int:usermodel_id>',methods=["DELETE"])
def delete_trail(usermodel_id):
    usermodel=UserModel.query.get(usermodel_id)
    if usermodel:
        db.session.delete(usermodel)
        db.session.commit()
        return jsonify({"message":"Trail got deleted"})
    else:
        return jsonify({"message":"Error in deleting specific id"}),404










if __name__=='__main__':
    app.run(debug=True)

