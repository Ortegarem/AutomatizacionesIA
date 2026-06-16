from flask import (
    Flask,
    jsonify,
    send_file,
    render_template
)
import pandas as pd
import os
import subprocess
import sys
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

print("BASE_DIR =", BASE_DIR)
print("PATH =", sys.path)


app = Flask(__name__)

# ==================================================
# CONFIGURACIÓN DE RUTAS
# ==================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

ARCHIVO_EXCEL = os.path.join(
    BASE_DIR,
    "salida",
    "excel",
    "facturas_consolidadas_v2.xlsx"
)
ARCHIVO_PDF = os.path.join(
    BASE_DIR,
    "salida",
    "informes",
    "Informe_IA.pdf"
)

ARCHIVO_LOG = os.path.join(
    BASE_DIR,
    "logs",
    "sistema.log"
)

# ==================================================
# INICIO
# ==================================================

@app.route("/")
def inicio():

    return jsonify({
        "mensaje": "API Automatizaciones IA funcionando",
        "endpoints": [
            "/",
            "/kpis",
            "/facturas"
        ]
    })

# ==================================================
# KPIs
# ==================================================

@app.route("/kpis")
def kpis():

    try:

        df = pd.read_excel(ARCHIVO_EXCEL)

        total = float(df["Total"].sum())

        cantidad = int(len(df))

        promedio = float(df["Total"].mean())

        cliente_principal = (
            df.groupby("Cliente")["Total"]
            .sum()
            .idxmax()
        )

        participacion = (
            df.groupby("Cliente")["Total"]
            .sum()
            .max()
            / total
        ) * 100

        return jsonify({

            "cantidad_facturas": cantidad,

            "facturacion_total": round(total, 2),

            "promedio_factura": round(promedio, 2),

            "cliente_principal": cliente_principal,

            "participacion_cliente_principal": round(
                participacion, 2
            )

        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


# ==================================================
# FACTURAS
# ==================================================

@app.route("/facturas")
def facturas():

    try:

        df = pd.read_excel(ARCHIVO_EXCEL)

        return df.to_json(
            orient="records",
            force_ascii=False
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
        
# ==================================================
# PROCESAR SISTEMA COMPLETO
# ==================================================

@app.route("/procesar")
def procesar():

    try:

        subprocess.Popen(
            [
                "python",
                r"C:\AutomatizacionesIA\main.py"
            ]
        )

        return jsonify({

            "estado": "OK",

            "mensaje":
            "Proceso lanzado correctamente"

        })

    except Exception as e:

        return jsonify({

            "estado": "ERROR",

            "mensaje": str(e)

        }), 500
        
# ==================================================
# ESTADO
# ==================================================
from datetime import datetime

@app.route("/estado")
def estado():

    try:

        existe_excel = os.path.exists(
            ARCHIVO_EXCEL
        )

        return jsonify({

            "estado": "ACTIVO",

            "fecha_consulta":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "excel_encontrado":
            existe_excel,

            "api":
            "operativa"

        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
# ==================================================
# DESCARGA PDF
# ==================================================
@app.route("/descargar-pdf")
def descargar_pdf():

    try:

        ruta_pdf = (
            r"C:\AutomatizacionesIA\salida\informes\Informe_IA.pdf"
        )

        return send_file(
            ruta_pdf,
            as_attachment=True
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
        
# ==================================================
# DASHBOARD
# ==================================================  
@app.route("/dashboard")
def dashboard():

    try:

        df = pd.read_excel(
            ARCHIVO_EXCEL
        )

        total = float(
            df["Total"].sum()
        )

        cantidad = len(df)

        promedio = float(
            df["Total"].mean()
        )

        cliente_principal = (
            df.groupby("Cliente")["Total"]
            .sum()
            .idxmax()
        )

        participacion = (
            df.groupby("Cliente")["Total"]
            .sum()
            .max()
            / total
        ) * 100

        return render_template(

            "dashboard.html",

            total=f"${total:,.0f}",

            cantidad=cantidad,

            promedio=f"${promedio:,.0f}",

            cliente=cliente_principal,

            participacion=f"{participacion:.2f}%"

        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
# ==================================================
# LOGS
# ==================================================
@app.route("/logs")
def logs():

    try:

        archivo_log = r"C:\AutomatizacionesIA\logs\sistema.log"

        with open(
            archivo_log,
            "r",
            encoding="utf-8"
        ) as f:

            lineas = f.readlines()

        ultimas = lineas[-20:]

        return jsonify({
            "ultimos_eventos":
            [x.strip() for x in ultimas]
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
        
# ==================================================
# GRÁFICOS
# ==================================================
@app.route("/datos-graficos")
def datos_graficos():

    try:

        df = pd.read_excel(ARCHIVO_EXCEL)

        resumen = (
            df.groupby("Cliente")["Total"]
            .sum()
            .reset_index()
        )

        return jsonify({

            "clientes":
                resumen["Cliente"].tolist(),

            "totales":
                resumen["Total"].tolist()

        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
        
# ==================================================
# TABLAS
# ==================================================
@app.route("/tabla-facturas")
def tabla_facturas():

    try:

        df = pd.read_excel(ARCHIVO_EXCEL)

        return jsonify(
            df.to_dict(
                orient="records"
            )
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

# ==================================================
# OLLAMA IA
# ==================================================        
@app.route("/ia")
def ia():

    try:

        from modulos.ollama_local import consultar_ia

        respuesta = consultar_ia(
            "Explica la importancia de la automatización empresarial."
        )

        return jsonify({
            "respuesta": respuesta
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

     

# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
     
    
    )
    
    
    