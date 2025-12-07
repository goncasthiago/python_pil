# 🖼️ Image Processing Lab with Python & Pillow

Laboratório que fiz pelo Qwiklabs da Google que demonstra como processar imagens utilizando Python e a biblioteca Pillow, realizando as seguintes operações:

- Correção automática de extensões (.tiff) quando o arquivo é um TIFF sem extensão válida

- Rotação das imagens 90° clockwise

- Redimensionamento de 192×192 para 128×128

- Conversão para o modo adequado para JPEG (RGB)

- Salvamento das imagens processadas em uma nova pasta (/opt/icons/), no formato .jpeg

## Objetivo
O objetivo é automatizar o tratamento de imagens de um diretório contendo arquivos em TIFF, inclusive aqueles sem extensão.

## 📂 Estrutura do Projeto
/home/student/
│
├── images/          # Pasta de entrada das imagens TIFF
│     ├── image1.tiff
│     ├── ic_edit_location_black_48dp (sem extensão)
│     └── ...
│
├── changeImage.py   # Script principal
└── README.md

## 🔧 Funcionalidades do Script

O script:

✔ Detecta o tipo real das imagens

Arquivos sem extensão (como ic_edit_location_black_48dp) são reconhecidos com imghdr.

✔ Corrige automaticamente a extensão

Se o arquivo for TIFF mas não tiver .tiff ou .tif, o script renomeia:

ic_edit_location_black_48dp → ic_edit_location_black_48dp.tiff

✔ Converte para o modo compatível com JPEG

Imagens que são L, P, LA, 1, etc., são convertidas para RGB.

✔ Rotaciona 90° no sentido horário

img.rotate(-90, expand=True)

✔ Redimensiona para 128×128

Mantendo preenchimento correto.

✔ Salva tudo em /opt/icons/

Sempre como .jpeg.

## ▶️ Como executar

Instale o Pillow:
```bash
pip3 install pillow
```

Baixe as imagens e prepare a pasta inicial
```bash
curl -c ./cookie -s -L "https://drive.google.com/uc?export=download&id=$11hg55-dKdHN63yJP20dMLAgPJ5oiTOHF" > /dev/null | curl -Lb ./cookie "https://drive.google.com/uc?export=download&confirm=`awk '/download/ {print $NF}' ./cookie`&id=11hg55-dKdHN63yJP20dMLAgPJ5oiTOHF" -o images.zip && sudo rm -rf cookie

unzip images.zip
```

Torne o script executável:

```bash
chmod +x changeImage.py
```

Execute:

```bash
./changeImage.py
```

## 📌 Observações Importantes

Arquivos ocultos como .DS_Store são ignorados automaticamente.

O script não sobrescreve imagens de entrada, somente cria novas na pasta /opt/icons/.

A pasta /opt/icons/ deve existir ou ser criada com permissão de escrita.

## 📜 Licença

Este projeto é apenas para fins educacionais e laboratoriais. Você pode reutilizá-lo livremente.