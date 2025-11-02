from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber
import re

from bank_regex import BANK_REGEX

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Credit Card Parser API is running!"

@app.route('/upload', methods=['POST'])
def upload_pdf():
    file = request.files.get('file')
    bank = request.form.get('bank') 

    if not file:
        return jsonify({'error': 'No file uploaded'}), 400
    
    if not bank:
        return jsonify({'error': 'Bank not selected'}), 400

    with pdfplumber.open(file) as pdf:
        text = ''
        for page in pdf.pages:
            text += page.extract_text() + '\n'

    # Extract key data using regex
    bank_key = bank.lower()
    patterns = BANK_REGEX.get(bank_key, BANK_REGEX['default'])

    # Extract key data using selected regex
    data = {}
    data['card_issuer'] = re.search(patterns['issuer'], text, re.IGNORECASE).group(1).strip() if re.search(patterns['issuer'], text, re.IGNORECASE) else bank.upper() + " Credit Card"
    data['card_number'] = re.search(patterns['card'], text).group(1).strip() if re.search(patterns['card'], text) else ''
    data['statement_date'] = re.search(patterns['statement'], text).group(1) if re.search(patterns['statement'], text) else ''
    data['payment_due_date'] = re.search(patterns['due'], text, re.DOTALL).group(1) if re.search(patterns['due'], text, re.DOTALL) else ''
    data['total_dues'] = re.search(patterns['total'], text, re.DOTALL).group(1) if re.search(patterns['total'], text, re.DOTALL) else ''
    data['minimum_amount_due'] = re.search(patterns['min'], text, re.DOTALL).group(1) if re.search(patterns['min'], text, re.DOTALL) else ''


    transactions = []
    transaction_pattern = re.compile(
        r'(\d{2}/\d{2}/\d{4})\s+([A-Za-z0-9\s\.\&\-\(\)#/]+?)\s+([\d,]+\.\d{2}\s*(?:Cr)?)'
    )

    for match in transaction_pattern.findall(text):
        date, description, amount = match
        transactions.append({
            "date": date.strip(),
            "description": description.strip(),
            "amount": amount.strip()
        })

    if transactions:
        data['transactions'] = transactions

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
