import pymupdf 

# Extracting text from pdf

# def extract_text(file):
#     pdf = pymupdf.open(file)
#     with open("extracted.txt", "w", encoding="utf-8") as f:
#         for page in pdf:
#             text = page.get_text()
#             f.write(text + "\n")

#     pdf.close()
#     print("PDF extracted successfully")

# extract_text("Application.pdf")

#Extracting text from text file and writing in a pdf file

def getlines(text_file):
    with open(text_file) as file:
        lines = file.readlines()
    lines = [line.rstrip('\n') for line in lines]
    return lines

def write_alternate(text,pdf_file):
    lines = getlines(text)
    alternate_lines = lines[::2]
    pdf = pymupdf.open()
    page = pdf.new_page()
    text = '\n'.join(alternate_lines)
    page.insert_text((72, 72), text)  
    pdf.save(pdf_file)
    pdf.close()
    print(f"PDF saved as {pdf_file}")

write_alternate("extracted.txt","newpdf.pdf")

