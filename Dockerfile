FROM python:3.12-slim
WORKDIR /usr/src/app
COPY . . 
RUN pip install -r requirements.txt
EXPOSE 5000
ENV PORT=5000
CMD ["python", "meme_generator.py"]
