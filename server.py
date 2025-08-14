from flask import Flask, render_template_string, request, send_file
import pandas as pd
from io import BytesIO
from datetime import datetime

app = Flask(__name__)
oppdrag_list = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        oppdrag = {
            'kunde': request.form['kunde'],
            'adresse': request.form['adresse'],
            'dato': request.form['dato'],
            'beskrivelse': request.form['beskrivelse'],
            'montor': request.form['montor']
        }
        oppdrag_list.append(oppdrag)
    return render_template_string(open("index.html").read(), oppdrag=oppdrag_list)

@app.route('/export')
def export_excel():
    df = pd.DataFrame(oppdrag_list)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Oppdrag')
    output.seek(0)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return send_file(output, download_name=f"oppdrag_{timestamp}.xlsx", as_attachment=True)

app.run(host='0.0.0.0', port=3000)
