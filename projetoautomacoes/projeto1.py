import PyPDF2
import os

merger = PyPDF2.PdfMerger()

lista_arquivos = os.listdir('arquivos')
lista_arquivos.sort()
print(lista_arquivos)

for arquivo in lista_arquivos:
    if ".pdf" in arquivo:
        merger.append(f'arquivos/{arquivo}')

merger.write("PDF Final.pdf")

#projeto para mesclar arquivos PDF, utilizando a biblioteca PyPDF2. O código percorre a pasta "arquivos", seleciona os arquivos PDF, ordena-os e os mescla em um único arquivo chamado "PDF Final.pdf". Certifique-se de ter a biblioteca PyPDF2 instalada e de que os arquivos PDF estejam na pasta "arquivos" para que o código funcione corretamente.    

        
