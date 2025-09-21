
# Detecção Facial com Ajuste de Retângulo e Landmarks
Guilherme Rezenbe Bezerra || RM: 95808
Gustavo Brisqui Martinez || RM: 97969
Matheus Brisqui Martinez || RM: 97892

## Objetivo

Este projeto tem como objetivo demonstrar a detecção facial em tempo real utilizando a biblioteca **OpenCV** com **Haar Cascade** para detecção de rostos e **MediaPipe** para detecção de **landmarks faciais**. O sistema permite ajustar o tamanho do retângulo ao redor do rosto com parâmetros dinâmicos e visualizar os pontos-chave do rosto, como os olhos, nariz e boca.

O código permite ajustar em tempo real os parâmetros de detecção, como `scaleFactor` e `minNeighbors`, e exibe informações sobre esses parâmetros no vídeo.

## Execução

### Requisitos

- **Python** (versão 3.6 ou superior).
- **Bibliotecas**:
  - **OpenCV**: Biblioteca para processamento de imagens e vídeos.
  - **MediaPipe**: Biblioteca do Google para detecção e rastreamento de landmarks faciais.
  - **Numpy**: Biblioteca para operações numéricas.

### Instalação das Dependências

Para instalar as dependências necessárias, execute o seguinte comando no terminal:

```bash
pip install opencv-python mediapipe numpy
```

### Rodando o Projeto

1. Clone este repositório para a sua máquina:

   ```bash
   git clone https://github.com/seuusuario/detecao_facial.git
   ```

2. Navegue até o diretório do projeto:

   ```bash
   cd detecao_facial
   ```

3. Execute o código Python:

   ```bash
   python nome_do_arquivo.py
   ```

4. A janela da câmera será aberta e a detecção de rostos com landmarks será exibida ao vivo. Use as teclas **'i'** e **'d'** para ajustar o **`scaleFactor`** e as teclas **'w'** e **'s'** para ajustar o **`minNeighbors`**.

5. Pressione **'q'** para fechar o programa.

## Dependências

Este projeto requer as seguintes dependências:

- **OpenCV**: Biblioteca para processamento de imagens e vídeos.
- **MediaPipe**: Biblioteca do Google para detecção e rastreamento de landmarks faciais.
- **Numpy**: Biblioteca para operações numéricas.

Você pode instalar todas as dependências com o comando:

```bash
pip install opencv-python mediapipe numpy
```

## Parâmetros Ajustáveis

O código permite ajustar os seguintes parâmetros de detecção facial:

- **scaleFactor**: Parâmetro que controla o fator de escala da imagem. Aumenta a detecção de rostos em distâncias maiores, mas pode reduzir a precisão. 
  - **Teclas**: Use **'i'** para aumentar e **'d'** para diminuir.
  - Valor inicial: **1.1**.

- **minNeighbors**: Número mínimo de vizinhos necessários para considerar uma detecção de rosto. Aumentar o valor pode reduzir falsos positivos, mas tornar a detecção mais difícil.
  - **Teclas**: Use **'w'** para aumentar e **'s'** para diminuir.
  - Valor inicial: **5**.

- **Margem do Retângulo**: A margem ao redor do rosto detectado, ajustada para garantir que o retângulo cubra todo o rosto. Valor inicial: **40** pixels.

- **Landmarks**: Padrão de **landmarks** mostrados. O código atualmente exibe pontos importantes como olhos, nariz e boca, mas você pode ajustar os pontos se necessário.

## Como Funciona

1. O código usa **OpenCV** para capturar o vídeo da câmera e detectar rostos utilizando **Haar Cascade**.
2. Usamos **MediaPipe** para detectar pontos-chave (landmarks) no rosto, como olhos, nariz, boca, etc.
3. O retângulo ao redor do rosto é desenhado, e o código permite ajustar sua área utilizando **scaleFactor** e **minNeighbors**.
4. Os parâmetros ajustáveis são exibidos em tempo real no vídeo.

## Exibição no Vídeo

O vídeo exibirá:

- **Retângulo ao redor do rosto**: Desenhado com base na detecção facial, com possibilidade de ajustar o tamanho.
- **Landmarks faciais**: Pontos-chave do rosto (olhos, nariz, boca) desenhados como círculos vermelhos.
- **Parâmetros**: Informações sobre os valores atuais de `scaleFactor` e `minNeighbors` mostradas no topo da tela.

---

## Licença

MIT License

Copyright (c) 2025 Guilherme Rezenbe Bezerra, Gustavo Brisqui Martinez, Matheus Brisqui Martinez

Permissão é concedida, gratuitamente, a qualquer pessoa que obtenha uma cópia deste software e arquivos de documentação associados (o "Software"), para lidar no Software sem restrições, incluindo, sem limitação, os direitos de usar, copiar, modificar, fundir, publicar, distribuir, sublicenciar e/ou vender cópias do Software, e para permitir que as pessoas a quem o Software é fornecido o façam, sob as seguintes condições:

A(s) cópia(s) do Software devem conter a nota de copyright acima e esta permissão em todos os materiais de divulgação ou outros materiais que contenham o Software.

O Software é fornecido "no estado em que se encontra", sem qualquer garantia expressa ou implícita, incluindo, mas não se limitando a, garantias implícitas de comercialização e adequação a um determinado fim. Em nenhum caso os autores ou detentores de copyright serão responsáveis por qualquer reclamação, dano ou outra responsabilidade, seja em uma ação contratual, ato ilícito ou outro, decorrente de ou em conexão com o Software ou o uso ou outros negócios no Software.

2025 Guilherme Rezenbe Bezerra, Gustavo Brisqui Martinez, Matheus Brisqui Martinez