FROM python:3.10-slim

WORKDIR /app

RUN pip install --no-cache-dir pytest

COPY . .

RUN chmod +x solution.sh run-tests.sh

CMD ["bash"]