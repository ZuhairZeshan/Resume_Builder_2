from flask import Flask, render_template, request, send_file
import pdfkit
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/form/<int:template_id>')
def form(template_id):
    return render_template('form.html', template_id=template_id)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.form.to_dict()
    template_id = int(data.get("template_id", 1))

    # Choose template
    template = f"resume{template_id}.html"

    rendered = render_template(template, data=data)

    # Save PDF
    pdf_path = os.path.join("output", "resume.pdf")
    pdfkit.from_string(rendered, pdf_path)

    return send_file(pdf_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
