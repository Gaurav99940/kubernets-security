FROM python:3.12-slim
RUN useradd -m flaskuser 
WORKDIR /app
COPY . /app
RUN pip install flask 
USER flaskuser
EXPOSE 5000
CMD [ "python", "app.py" ]
