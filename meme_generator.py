from flask import Flask
from flask import render_template
from flask import request
from PIL import Image, ImageDraw, ImageFont
import os
import io
import base64

FONT_PATH = os.path.join(os.path.dirname(__file__), "fonts", "impact.ttf")

app = Flask(__name__)
@app.route("/", methods = ["GET","POST"])
def index():
    meme = None
    if request.method == "POST":
        textTop = request.form.get("top")
        textBottom = request.form.get("bottom")
        file = request.files.get("slika")
        
        print(textTop, textBottom, file)
        with Image.open(file) as image:


            fnt = ImageFont.truetype(FONT_PATH,image.width//10)
            d = ImageDraw.Draw(image)
            bboxTop = d.textbbox((0,0), textTop, font=fnt, stroke_width = image.width//150)
            sirinaTop = bboxTop[2] - bboxTop[0]
            bboxBot = d.textbbox((0,0), textBottom, font=fnt, stroke_width = image.width//150)
            sirinaBot = bboxBot[2] - bboxBot[0]
            visinaBot = bboxBot[3] - bboxBot[1]

            d.text((image.width/2 - (sirinaBot/2),image.height-visinaBot-image.height/15), textBottom, font=fnt, fill=(255,255,255,255), stroke_width = image.width//150, stroke_fill = "black")
            d.text((image.width/2 - (sirinaTop/2),image.height/50), textTop, font=fnt, fill=(255,255,255,255), stroke_width = image.width//150, stroke_fill = "black")

            buf = io.BytesIO()
            image.save(buf, format="PNG")
            meme = base64.b64encode(buf.getvalue()).decode()
    return render_template("index.html", meme=meme)
if __name__ == "__main__":
    app.run(host="0.0.0.0",port=os.environ.get("PORT", 5000))