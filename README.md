📄 Conversor e Binarizador de Imagens para OCR

📌 Sobre o projeto

Este projeto foi desenvolvido com o objetivo de automatizar o processamento de um acervo de aproximadamente 7.000 imagens contendo textos manuscritos.

A solução realiza a conversão em lote de imagens (.jpg/.png) para o formato .tiff, aplicando técnicas de binarização e pré-processamento, com foco em preparar os dados para leitura por sistemas de OCR (Reconhecimento Óptico de Caracteres).

🚀 Funcionalidades
    ✔️ Conversão em lote de imagens para .tiff
    ✔️ Binarização adaptativa (fundo branco e texto preto)
    ✔️ Redução de ruído e melhoria de contraste
    ✔️ Interface simples para seleção de pastas (Tkinter)
    ✔️ Barra de progresso para acompanhamento do processamento
    ✔️ Compatível com grandes volumes de imagens

🛠️ Tecnologias utilizadas
 - Python
 - p OpenCV (cv2) – processamento de imagens
 - Tkinter – interface gráfica simples
 - tqdm – barra de progresso

🧠 Como funciona

O pipeline de processamento segue as seguintes etapas:

 1) Leitura da imagem em escala de cinza
 2) Aplicação de filtros para redução de ruído
 3) Binarização adaptativa para separação de fundo e texto
 4) Conversão e salvamento no formato .tiff

Esse processo melhora significativamente a qualidade das imagens para uso em sistemas de OCR.

▶️ Como executar
Instale as dependências:
 - pip install opencv-python tqdm
   
Execute o script:
 - python normal.py
   
Selecione:
 - Pasta de entrada (imagens)
 - Pasta de saída (arquivos .tiff)

🎯 Objetivo
 - Automatizar um processo manual e repetitivo, garantindo:
 - Ganho de produtividade
 - Padronização das imagens
 - Melhor desempenho em leitura por IA

📈 Resultados
 - Processamento eficiente de milhares de imagens
 - Redução significativa do trabalho manual
 - Preparação otimizada para OCR

📬 Contato
 - Caso queira trocar uma ideia ou saber mais sobre o projeto, fique à vontade para entrar em contato.
