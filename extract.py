import sys
try:
    from pypdf import PdfReader
    reader = PdfReader('C:/Users/bushu/OneDrive/AI interior style recommender.pdf')
    text = ''
    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            text += txt + '\n'
    with open('C:/Users/bushu/OneDrive/Desktop/ai interior style recommender system/extracted_doc.txt', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Extracted successfully.')
except Exception as e:
    print(f'Error: {e}')
