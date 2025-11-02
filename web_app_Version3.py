#!/usr/bin/env python3
"""
Simple Flask web interface to browse PDFs and show explanations per page.

- Lists PDF files in the repository root.
- Provides a viewer page that uses PDF.js (client-side) to render selected PDF page.
- Fetches the corresponding explanations file from /explanations/<pdf_name>/page_<n>.txt and displays it below the viewer.
"""
import os
from flask import Flask, render_template, send_from_directory, jsonify, abort

app = Flask(__name__, static_folder='web/static', template_folder='web/templates')

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))  # project root

def list_pdfs():
    files = []
    for entry in os.listdir(REPO_ROOT):
        if entry.lower().endswith('.pdf') and os.path.isfile(os.path.join(REPO_ROOT, entry)):
            files.append(entry)
    files.sort()
    return files

@app.route('/')
def index():
    pdfs = list_pdfs()
    return render_template('index.html', pdfs=pdfs)

@app.route('/pdf/<path:pdf_name>')
def serve_pdf(pdf_name):
    pdf_path = os.path.join(REPO_ROOT, pdf_name)
    if not os.path.isfile(pdf_path):
        abort(404)
    # serve from repo root
    return send_from_directory(REPO_ROOT, pdf_name)

@app.route('/explanation/<path:pdf_name>/<int:page_num>')
def get_explanation(pdf_name, page_num):
    explanations_dir = os.path.join(REPO_ROOT, 'explanations', pdf_name)
    file_name = f"page_{page_num}.txt"
    file_path = os.path.join(explanations_dir, file_name)
    if not os.path.isfile(file_path):
        return jsonify({"exists": False, "content": ""})
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    return jsonify({"exists": True, "content": content})

if __name__ == '__main__':
    # debug mode for local testing
    app.run(debug=True, host='127.0.0.1', port=5000)