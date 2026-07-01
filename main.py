import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

book = askopenfilename()

with open(book, 'rb') as f:
    pdfReader = PyPDF2.PdfReader(f)
    pages = len(pdfReader.pages)

    player = pyttsx3.init()

    for num in range(pages):
        page = pdfReader.pages[num]
        text = page.extract_text()
        if text:
            player.say(text)

    player.runAndWait()