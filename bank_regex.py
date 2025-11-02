BANK_REGEX = {
    "hdfc": {
        "issuer": r'(HDFC\s*Bank.*Credit\s*Card)',
        "card": r'Card\s*No[:\s]*([\d\sXx]+)',
        "statement": r'Statement\s*Date[:\s]*(\d{2}/\d{2}/\d{4})',
        "due": r'Payment\s*Due\s*Date.*?(\d{2}/\d{2}/\d{4})',
        "total": r'Total\s+Dues.*?([\d,]+\.\d{2})',
        "min": r'Minimum\s*Amount\s*Due.*?([\d,]+\.\d{2})',
    },
    "sbi": {
        "issuer": r'(State\s*Bank\s*of\s*India.*Credit\s*Card)',
        "card": r'Card\s*Number[:\s]*([\d\sXx]+)',
        "statement": r'Statement\s*Period[:\s]*(\d{2}/\d{2}/\d{4})\s*to\s*\d{2}/\d{2}/\d{4}',
        "due": r'Due\s*Date[:\s]*(\d{2}/\d{2}/\d{4})',
        "total": r'Total\s*Outstanding[:\s]*([\d,]+\.\d{2})',
        "min": r'Minimum\s*Amount\s*Payable[:\s]*([\d,]+\.\d{2})',
    },
    "icici": {
        "issuer": r'(ICICI\s*Bank.*Credit\s*Card)',
        "card": r'Card\s*No\.?[:\s]*([\d\sXx]+)',
        "statement": r'Statement\s*Date[:\s]*(\d{2}-\d{2}-\d{4})',
        "due": r'Payment\s*Due\s*Date[:\s]*(\d{2}-\d{2}-\d{4})',
        "total": r'Total\s*Due[:\s]*([\d,]+\.\d{2})',
        "min": r'Minimum\s*Due[:\s]*([\d,]+\.\d{2})',
    },
    "axis": {
        "issuer": r'(Axis\s*Bank.*Credit\s*Card)',
        "card": r'Card\s*Number[:\s]*([\d\sXx]+)',
        "statement": r'Statement\s*Date[:\s]*(\d{2}/\d{2}/\d{4})',
        "due": r'Payment\s*Due\s*Date[:\s]*(\d{2}/\d{2}/\d{4})',
        "total": r'Total\s*Outstanding[:\s]*([\d,]+\.\d{2})',
        "min": r'Minimum\s*Amount\s*Due[:\s]*([\d,]+\.\d{2})',
    },
    "default": {
        "issuer": r'(.*Credit\s*Card)',
        "card": r'Card\s*No[:\s]*([\d\sXx]+)',
        "statement": r'Statement\s*Date[:\s]*(\d{2}/\d{2}/\d{4})',
        "due": r'Payment\s*Due\s*Date.*?(\d{2}/\d{2}/\d{4})',
        "total": r'Total\s+Dues.*?([\d,]+\.\d{2})',
        "min": r'Minimum\s*Amount\s*Due.*?([\d,]+\.\d{2})',
    }
}
