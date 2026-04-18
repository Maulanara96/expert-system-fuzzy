import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    # Mengarahkan Flask untuk membaca file index.html di dalam folder templates
    return render_template('index.html')

@app.route('/api/diagnosa', methods=['POST'])
def api_diagnosa():
    data = request.json
    val_suhu = float(data.get('suhu', 85))
    val_rpm = float(data.get('rpm', 900))

    suhu = ctrl.Antecedent(np.arange(0, 151, 1), 'suhu')
    rpm = ctrl.Antecedent(np.arange(0, 3001, 1), 'rpm')
    diagnosa = ctrl.Consequent(np.arange(0, 101, 1), 'diagnosa')

    suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 60])
    suhu['normal'] = fuzz.trapmf(suhu.universe, [60, 70, 95, 105])
    suhu['panas'] = fuzz.trapmf(suhu.universe, [90, 110, 150, 150])

    rpm['rendah'] = fuzz.trimf(rpm.universe, [0, 0, 800])
    rpm['normal'] = fuzz.trapmf(rpm.universe, [800, 850, 1000, 1100])
    rpm['tinggi'] = fuzz.trapmf(rpm.universe, [1000, 1200, 3000, 3000])

    diagnosa['aman'] = fuzz.trimf(diagnosa.universe, [0, 0, 50])
    diagnosa['waspada'] = fuzz.trimf(diagnosa.universe, [30, 50, 70])
    diagnosa['bahaya'] = fuzz.trimf(diagnosa.universe, [60, 100, 100])

    rule1 = ctrl.Rule(suhu['panas'] & rpm['normal'], diagnosa['bahaya'])
    rule2 = ctrl.Rule(suhu['normal'] & rpm['tinggi'], diagnosa['waspada'])
    rule3 = ctrl.Rule(suhu['normal'] & rpm['normal'], diagnosa['aman'])
    rule4 = ctrl.Rule(suhu['panas'] & rpm['tinggi'], diagnosa['bahaya'])
    rule5 = ctrl.Rule(suhu['dingin'], diagnosa['aman'])

    diagnosa_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
    simulasi = ctrl.ControlSystemSimulation(diagnosa_ctrl)

    simulasi.input['suhu'] = val_suhu
    simulasi.input['rpm'] = val_rpm

    try:
        simulasi.compute()
        skor = simulasi.output['diagnosa']

        if skor >= 75:
            status, saran = "🚨 BAHAYA (KRITIS)", "Matikan mesin segera! Cek kebocoran atau mampet pada sistem radiator."
        elif 50 <= skor < 75:
            status, saran = "⚠️ WASPADA (MENENGAH)", "Pembakaran kurang sempurna. Periksa kondisi busi atau filter udara mobil."
        else:
            status, saran = "✅ AMAN", "Mesin dalam kondisi normal dan optimal. Tetap lakukan perawatan rutin."

        fig, ax = plt.subplots(figsize=(8, 4))
        diagnosa.view(sim=simulasi)

        img = io.BytesIO()
        plt.savefig(img, format='png', bbox_inches='tight', transparent=True)
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode('utf8')
        plt.close()

        return jsonify({
            'success': True,
            'skor': float(skor),
            'status': status,
            'saran': saran,
            'plot_url': plot_url
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Mode debug diaktifkan agar saat di-run di laptop, jika ada error langsung terlihat
    app.run(debug=True)