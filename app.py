from flask import Flask, render_template, request, send_from_directory
import os
import PyPDF2

app = Flask(__name__)

DATASET_FOLDER = 'datasets'

def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0: return 0
    
    lps = compute_lps(pattern)
    i = 0  # index untuk text
    j = 0  # index untuk pattern
    count = 0
    
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        
        if j == m:
            count += 1
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return count


@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    keyword = ""
    if request.method == 'POST':
        keyword = request.form.get('keyword', '').lower()
        if keyword:
            if os.path.exists(DATASET_FOLDER):
                for filename in os.listdir(DATASET_FOLDER):
                    if filename.endswith('.pdf'):
                        filepath = os.path.join(DATASET_FOLDER, filename)
                        try:
                            with open(filepath, 'rb') as f:
                                pdf_reader = PyPDF2.PdfReader(f)
                                full_text = ""
                                for page in pdf_reader.pages:
                                    content = page.extract_text()
                                    if content:
                                        full_text += content.lower()

                                count = kmp_search(full_text, keyword)
                                if count > 0:
                                    results.append({'file': filename, 'count': count})
                        except Exception as e:
                            print(f"Error membaca {filename}: {e}")

            results = sorted(results, key=lambda x: x['count'], reverse=True)

    return render_template('index.html', results=results, keyword=keyword)

@app.route('/view/<filename>')
def view_file(filename):
    return send_from_directory(DATASET_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True) 