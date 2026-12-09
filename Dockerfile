FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY mixed-results.csv .
COPY results.csv .
COPY testexam.csv .
COPY testoutput.txt .
CMD ["python3", "batch_runner.py testexam.csv testoutput.txt"]
