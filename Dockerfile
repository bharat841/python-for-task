FROM python:3.9-slim
WORKDIR  /apP
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8080
CMD ["python","app.py"]