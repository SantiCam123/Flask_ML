from flask import Flask, request
import pandas as pd
import pickle
from sqlalchemy import create_engine

app = Flask(__name__)

churro = "postgresql://my_postgress_9cou_user:sYtap9tRhJeVDFnxNL0pAEprkLraJ1mN@dpg-d4k3b87pm1nc73adcjhg-a.frankfurt-postgres.render.com/my_postgress_9cou"
engine = create_engine(churro)

with open("model.pkl", "rb") as f:
    read_rf = pickle.load(f)

@app.route("/", methods=["GET"])
def hola():
    return "Todo Ok"

@app.route("/predict", methods=["GET"])
def predict():
    age = request.args.get("age", None)
    sex = request.args.get("sex", None)
    clase = request.args.get("clase", None)

    if age is None or sex is None or clase is None:
        return f"""<h1 style="color:red">Pasa argumento, forro...</h1>"""
        

    if age.isnumeric() == False or sex.isnumeric() == False or clase.isnumeric() == False:
        return f"""<h1 style="color:red">Número coño...</h1>"""
    
    survived = """<h1 style="color:green">Sobrevivió Épicamente</h1>""" if read_rf.predict([[age, sex, clase]])[0] else """<h1 style="color:red">Murió Tragicamente</h1>"""

    df = pd.DataFrame({"sex": [sex]
                    , "age": [age]
                    , "pclass": [clase]
                    , "survived": "Sobrevivió Épicamente" if read_rf.predict([[age, sex, clase]])[0] else "Murió Tragicamente"})

    df.to_sql("predicciones", con=engine, if_exists="append", index=None)

    return f"""Para la persona con {age}, sexo {sex} y clase {clase}, la predicción es de {survived}"""

if __name__ == "__main__":
    app.run(debug=True)