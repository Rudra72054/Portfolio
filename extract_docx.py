import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text_from_docx(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as zf:
            xml_content = zf.read('word/document.xml')
        
        tree = ET.fromstring(xml_content)
        namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        text = []
        for p in tree.findall('.//w:p', namespaces):
            paragraph_text = []
            for t in p.findall('.//w:t', namespaces):
                if t.text:
                    paragraph_text.append(t.text)
            if paragraph_text:
                text.append(''.join(paragraph_text))
        
        return '\n'.join(text)
    except Exception as e:
        return f"Error reading docx: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract.py <docx_file>")
        sys.exit(1)
        
    docx_file = sys.argv[1]
    if not os.path.exists(docx_file):
        print(f"File not found: {docx_file}")
        sys.exit(1)
        
    content = extract_text_from_docx(docx_file)
    print(content)
