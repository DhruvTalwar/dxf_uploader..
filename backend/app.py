from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

app = Flask(
    __name__,
    template_folder=os.path.join(ROOT_DIR, 'frontend', 'templates'),
    static_folder=os.path.join(ROOT_DIR, 'frontend', 'static')
)

DXF_FOLDER = os.path.join(BASE_DIR, 'media', 'uploads', 'dxf')
EXCEL_FOLDER = os.path.join(BASE_DIR, 'media', 'uploads', 'excel')

os.makedirs(DXF_FOLDER, exist_ok=True)
os.makedirs(EXCEL_FOLDER, exist_ok=True)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    dxf = request.files.get('dxf')
    excel = request.files.get('excel')

    if not dxf or dxf.filename == '':
        return "DXF file required", 400
    if not excel or excel.filename == '':
        return "Excel file required", 400

    dxf_name = secure_filename(dxf.filename)
    excel_name = secure_filename(excel.filename)

    dxf.save(os.path.join(DXF_FOLDER, dxf_name))
    excel.save(os.path.join(EXCEL_FOLDER, excel_name))

    return redirect(url_for('loading', dxf=dxf_name, excel=excel_name))


@app.route('/loading/<dxf>/<excel>')
def loading(dxf, excel):
    return render_template('loading.html', dxf=dxf, excel=excel)


@app.route('/ready/<dxf>/<excel>')
def ready(dxf, excel):
    return render_template('ready.html', dxf=dxf, excel=excel)


@app.route('/download/excel/<filename>')
def download_excel(filename):
    return send_from_directory(EXCEL_FOLDER, filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
