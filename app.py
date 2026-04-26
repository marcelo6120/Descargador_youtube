from flask import Flask, render_template, request
import yt_dlp
import os

# 1. PRIMERO: Creamos la aplicación
app = Flask(__name__)

# 2. SEGUNDO: Configuramos la carpeta de descargas
DOWNLOAD_FOLDER = 'descargas'
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

# 3. TERCERO: Definimos las rutas
@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/descargar', methods=['POST'])
def descargar():
    enlace = request.form['url']
    tipo = request.form['tipo']
    compat = request.form['compatibilidad']
    
    opciones = {
        'outtmpl': f'{DOWNLOAD_FOLDER}/%(title)s.%(ext)s',
        'noplaylist': True,
    }

    if tipo == 'audio':
        opciones.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        if compat == 'compatible':
            opciones.update({
                'format': 'bestvideo[ext=mp4][vcodec^=avc1]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'merge_output_format': 'mp4',
            })
        else:
            opciones.update({
                'format': 'bestvideo+bestaudio/best',
                'merge_output_format': 'mp4',
            })
    
    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = ydl.extract_info(enlace, download=True)
            titulo_video = info.get('title', 'Video')
        
        return render_template('exito.html', titulo=titulo_video)
    
    except Exception as e:
        return f"<h1>Error</h1><p>{str(e)}</p><a href='/'>Volver</a>"

# 4. CUARTO: Arrancamos el servidor
if __name__ == '__main__':
    app.run(port=5000, debug=True)