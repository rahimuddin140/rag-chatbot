from pypdf

def load_pdf(path):
    render = PdfRender(path)
    text =""
    for page in render.pages
     text +=page.extract_text()
    return text
if __name__ == "__main__":
   text = load_pdf("/Users/rahimgehlot/Downloads/ragxp/sample_company_handbook.pdf")
   print(text[:300])